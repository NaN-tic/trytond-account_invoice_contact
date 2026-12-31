
# This file is part of Tryton.  The COPYRIGHT file at the top level of
# this repository contains the full copyright notices and license terms.

from trytond.model import ModelView, fields
from trytond.modules.company.tests import CompanyTestMixin
from trytond.pool import Pool
from trytond.tests.test_tryton import ModuleTestCase, with_transaction

from ..invoice import ContactMixin


class AccountInvoiceContactTestCase(CompanyTestMixin, ModuleTestCase):
    'Test AccountInvoiceContact module'
    module = 'account_invoice_contact'

    @with_transaction()
    def test_contact_company_dependency(self):
        "Only the invoice requires a company for contact fields"
        class Document(ContactMixin, ModelView):
            "Document without a company"
            __name__ = 'test.document'
            party = fields.Many2One('party.party', "Party")
            invoice_address = fields.Many2One('party.address', "Address")

        Document.__setup__()
        Document.__post_setup__()
        Invoice = Pool().get('account.invoice')
        for name in ('allowed_invoice_contacts', 'invoice_contact'):
            with self.subTest(field=name):
                field = Document._fields[name]
                self.assertLessEqual(field.depends, set(Document._fields))
                self.assertNotIn('company', field.context)
                self.assertIn('company', Invoice._fields[name].depends)
                self.assertIn('company', Invoice._fields[name].context)


del ModuleTestCase
