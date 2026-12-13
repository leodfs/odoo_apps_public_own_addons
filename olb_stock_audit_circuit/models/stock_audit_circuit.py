from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class StockAuditCircuit(models.Model):
    _name = "stock.audit.circuit"
    _description = "Stock Audit Circuit"
    _order = "company_id, sequence, id"

    # Una triada: lo que se compra, la variacion que produce y la existencia
    # que queda. Un comercio tiene una; una empresa que fabrica, tres o
    # cuatro, y sumarlas da un numero sin significado contable.

    name = fields.Char(required=True, translate=True)
    sequence = fields.Integer(default=10)
    active = fields.Boolean(default=True)
    company_id = fields.Many2one(
        comodel_name="res.company",
        required=True,
        index=True,
        default=lambda self: self.env.company,
        ondelete="cascade",
    )
    currency_id = fields.Many2one(related="company_id.currency_id")
    purchase_role_id = fields.Many2one(
        comodel_name="account.audit.role",
        string="Purchases",
        required=True,
        ondelete="restrict",
        help="Accounts that receive what was bought.",
    )
    variation_role_id = fields.Many2one(
        comodel_name="account.audit.role",
        string="Change in Stock",
        required=True,
        ondelete="restrict",
        help="Accounts that receive the change the purchase made to the "
        "stock.",
    )
    linked_cost_role_id = fields.Many2one(
        comodel_name="account.audit.role",
        string="Costs Linked to the Purchase",
        ondelete="restrict",
        help="Freight, customs and agency costs that belong to the cost of "
        "the goods. They are part of the circuit and their balance is part of "
        "the residue.",
    )
    inventory_role_id = fields.Many2one(
        comodel_name="account.audit.role",
        string="Stock",
        ondelete="restrict",
        help="Balance sheet accounts the goods end up in. Not part of the "
        "residue: it is shown so the finding can be read against the balance.",
    )
    note = fields.Text()

    _sql_constraints = [
        (
            "company_name_uniq",
            "unique(company_id, name)",
            "A company cannot declare the same circuit twice.",
        ),
    ]

    @api.constrains("purchase_role_id", "variation_role_id")
    def _check_roles_differ(self):
        for circuit in self:
            if circuit.purchase_role_id == circuit.variation_role_id:
                raise ValidationError(
                    _(
                        "The purchase and the change in stock cannot be the "
                        "same role: the residue would always be zero."
                    )
                )

    def _compute_display_name(self):
        for circuit in self:
            circuit.display_name = circuit.name

    @api.model
    def _for_company(self, company):
        # Una sucursal no declara sus propios circuitos: lleva los de su
        # matriz, y mide sobre sus propios apuntes. Quien audita la sucursal
        # no tiene por que tener acceso a la matriz: los circuitos de esta se
        # leen sin la regla multicompania, solo para medir la sucursal.
        candidate = company
        while candidate:
            circuits = self.sudo().search([("company_id", "=", candidate.id)])
            if circuits:
                return circuits
            candidate = candidate.sudo().parent_id
        return self.browse()

    def _roles(self):
        self.ensure_one()
        return {
            "purchase": self.purchase_role_id,
            "variation": self.variation_role_id,
            "linked_cost": self.linked_cost_role_id,
        }

    def _accounts(self, kind, company=None):
        self.ensure_one()
        role = self[
            {
                "purchase": "purchase_role_id",
                "variation": "variation_role_id",
                "linked_cost": "linked_cost_role_id",
                "inventory": "inventory_role_id",
            }[kind]
        ]
        if not role:
            return self.env["account.account"].browse()
        return self.env["account.audit.role.map"]._resolve(
            company or self.company_id, role
        )
