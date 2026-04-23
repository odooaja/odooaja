from odoo import http
from odoo.http import request

class OdooAjaController(http.Controller):
    @http.route('/', type='http', auth="public", website=True, sitemap=True)
    def index(self, **kw):
        return request.render('odooaja.odooaja_home')
