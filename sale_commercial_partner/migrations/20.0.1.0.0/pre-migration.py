# Copyright 2026 The O-Team (https://the-o-team.com)
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

# Views of the previous version that this version no longer defines.
OBSOLETE_VIEWS = (
    "view_order_form",
    "res_config_settings_view_form",
)


def migrate(cr, version):
    """Switch off the views of the previous version this module no longer defines.

    Until the update ends, they stay in the database and still extend their
    parent views, whose new arch they may no longer fit: the update then fails
    on their xpath or on a field that is gone. Odoo deletes them itself at the
    end of the update.
    """
    cr.execute(
        """
        UPDATE ir_ui_view view
           SET active = FALSE
          FROM ir_model_data imd
         WHERE imd.model = 'ir.ui.view'
           AND imd.res_id = view.id
           AND imd.module = %s
           AND imd.name IN %s
        """,
        ("sale_commercial_partner", OBSOLETE_VIEWS),
    )
