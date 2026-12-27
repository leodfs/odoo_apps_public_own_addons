from odoo.tests import TransactionCase, tagged
from odoo.tools.pdf import (
    ArrayObject, DictionaryObject, NameObject, NumberObject, PdfFileReader, PdfFileWriter,
)

import io

from odoo.addons.olb_base_multi_records_report.models.ir_actions_report import IrActionsReport

REPORT_XMLID = 'base.ir_module_reference_print'


@tagged('post_install', '-at_install')
class TestMultiRecordsReport(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Report = cls.env['ir.actions.report'].with_context(force_report_rendering=True)
        cls.report = cls.env.ref(REPORT_XMLID)
        cls.modules = cls.env['ir.module.module'].search(
            [('name', 'in', ('base', 'web', 'olb_base_multi_records_report'))]
        )
        # Unsorted on purpose
        cls.res_ids = sorted(cls.modules.ids, reverse=True)

    def setUp(self):
        super().setUp()
        # Unit tests: do not call wkhtmltopdf, generate one blank page per body
        self.wkhtmltopdf_calls = []

        def _run_wkhtmltopdf(report, bodies, **kwargs):
            self.wkhtmltopdf_calls.append(len(bodies))
            writer = PdfFileWriter()
            for _body in bodies:
                writer.add_blank_page(width=595, height=842)
            stream = io.BytesIO()
            writer.write(stream)
            return stream.getvalue()

        self.patch(type(self.Report), '_run_wkhtmltopdf', _run_wkhtmltopdf)

    def _set_special(self, refs):
        self.patch(type(self.Report), '_get_report_ref_special_multi_records', lambda report: list(refs))

    def _spy_render_html(self):
        calls = []
        # Spy on the documents actually rendered by the report template
        original = type(self.Report)._get_rendering_context

        def _get_rendering_context(report, report_sudo, docids, data):
            calls.append(list(docids))
            return original(report, report_sudo, docids, data)

        self.patch(type(self.Report), '_get_rendering_context', _get_rendering_context)
        return calls

    def test_hook_default_is_empty(self):
        # The hook of this module, whatever other installed modules add to it
        # through their own overrides.
        self.assertEqual(IrActionsReport._get_report_ref_special_multi_records(self.env['ir.actions.report']), [])
        # And this module lists none of its own reports.
        refs = self.env['ir.actions.report']._get_report_ref_special_multi_records()
        self.assertFalse([ref for ref in refs if ref.startswith('olb_base_multi_records_report.')])

    def test_special_report_single_document(self):
        self._set_special([REPORT_XMLID])
        calls = self._spy_render_html()
        res_ids = list(self.res_ids)
        streams = self.Report._render_qweb_pdf_prepare_streams(REPORT_XMLID, {}, res_ids=res_ids)
        # One single rendering with all the records, sorted
        self.assertEqual(calls, [sorted(self.res_ids)])
        # One single document, linked to the first record
        self.assertEqual(list(streams), [min(self.res_ids)])
        self.assertEqual(len(self.wkhtmltopdf_calls), 1)
        pdf = PdfFileReader(io.BytesIO(streams[min(self.res_ids)]['stream'].getvalue()))
        # The whole document (all the records) is kept in the single stream
        self.assertEqual(len(pdf.pages), self.wkhtmltopdf_calls[0])

    def test_special_report_full_pdf(self):
        self._set_special([REPORT_XMLID])
        content, report_type = self.Report._render_qweb_pdf(REPORT_XMLID, res_ids=self.res_ids)
        self.assertEqual(report_type, 'pdf')
        self.assertTrue(content.startswith(b'%PDF'))

    def test_special_report_single_record(self):
        self._set_special([REPORT_XMLID])
        calls = self._spy_render_html()
        streams = self.Report._render_qweb_pdf_prepare_streams(REPORT_XMLID, {}, res_ids=self.res_ids[:1])
        self.assertEqual(calls, [self.res_ids[:1]])
        self.assertEqual(list(streams), self.res_ids[:1])

    def test_standard_report_unchanged(self):
        calls = self._spy_render_html()
        streams = self.Report._render_qweb_pdf_prepare_streams(REPORT_XMLID, {}, res_ids=list(self.res_ids))
        # Standard behaviour: one document per record
        self.assertEqual(calls, [self.res_ids])
        self.assertEqual(set(streams) - {False}, set(self.res_ids))

    def test_context_does_not_leak(self):
        self._set_special([REPORT_XMLID])
        calls = self._spy_render_html()
        self.Report._render_qweb_pdf_prepare_streams(REPORT_XMLID, {}, res_ids=list(self.res_ids))
        # A later rendering in the same environment is not affected
        self.Report._render_qweb_html(REPORT_XMLID, self.res_ids[:1])
        self.assertEqual(calls[-1], self.res_ids[:1])

    def test_standard_report_outlines_mismatch_no_duplicate(self):
        # Two pages and two top-level headings per record: the outlines do not
        # match the records, so each record is rendered again on its own, as in
        # the core method, and the whole document is not added a second time.
        def _run_wkhtmltopdf(report, bodies, **kwargs):
            writer = PdfFileWriter()
            dests = DictionaryObject()
            node = None
            for page in reversed(range(2 * len(bodies))):
                writer.add_blank_page(width=595, height=842)
                name = NameObject('/h%s' % page)
                dests[name] = ArrayObject([NumberObject(page), NameObject('/XYZ')])
                item = DictionaryObject({NameObject('/Dest'): name})
                if node is not None:
                    item[NameObject('/Next')] = node
                node = item
            writer._root_object[NameObject('/Dests')] = dests
            writer._root_object[NameObject('/Outlines')] = DictionaryObject({NameObject('/First'): node})
            stream = io.BytesIO()
            writer.write(stream)
            return stream.getvalue()

        self.patch(type(self.Report), '_run_wkhtmltopdf', _run_wkhtmltopdf)
        res_ids = self.res_ids[:2]
        content, _report_type = self.Report._render_qweb_pdf(REPORT_XMLID, res_ids=list(res_ids))
        self.assertEqual(len(PdfFileReader(io.BytesIO(content)).pages), 4)
        streams = self.Report._render_qweb_pdf_prepare_streams(REPORT_XMLID, {}, res_ids=list(res_ids))
        self.assertEqual(set(streams), set(res_ids))
        for res_id in res_ids:
            pdf = PdfFileReader(io.BytesIO(streams[res_id]['stream'].getvalue()))
            self.assertEqual(len(pdf.pages), 2)
