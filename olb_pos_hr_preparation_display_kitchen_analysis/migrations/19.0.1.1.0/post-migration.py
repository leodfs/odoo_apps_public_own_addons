"""Post-migration for 19.0.1.1.0: the stage history gets the employee.

The history written by the upgrade of Kitchen Analysis takes the employee of
its kitchen order. Nothing else changes.
"""
from odoo import SUPERUSER_ID, api


def migrate(cr, version):
    if not version:
        return
    env = api.Environment(cr, SUPERUSER_ID, {})
    env["pos.prep.stage.history"]._kitchen_fill_employee()
