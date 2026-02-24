# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.
{
    "name": "Tap Payment Gateway Integration",
    "author": "Softhealer Technologies",
    "license": "OPL-1",
    "website": "https://www.softhealer.com",
    "support": "support@softhealer.com",
    "category": "Accounting",
    "summary": "tap payment integration tap api integration pay via tap payment transaction payment with tap checkout with tap payment for ecommerce payment via tap payment extension payment gateway in kuwait payment acquirer in middle east payment gateway in saudi arabia integration for tap payment gateway odoo tap payment gateway odoo tap integration module odoo tap acquirer setup odoo tap api integration odoo tap checkout process odoo tap online payment system odoo tap configuration odoo tap connector app odoo tap website payment odoo tap ecommerce integration odoo tap transaction management odoo tap secure gateway odoo tap credit card processing odoo tap debit card support odoo tap refund option odoo tap recurring billing odoo tap automated reconciliation odoo tap transaction history odoo tap invoice payment flow odoo tap sale order integration odoo tap tokenization support odoo tap journal entry odoo tap multi currency gateway odoo tap payment validation odoo tap confirmation message odoo tap hosted checkout odoo tap redirection flow odoo tap merchant account setup odoo tap secure transaction odoo tap instant confirmation odoo tap settlement report odoo tap accounting integration odoo tap bank journal link odoo tap partial payment option odoo tap customer portal payment odoo tap portal access odoo tap order confirmation odoo tap reconciliation process odoo tap payment success status odoo tap transaction log odoo tap refund process odoo tap payment workflow odoo tap approval process odoo tap real time payment odoo tap seamless checkout odoo tap website sale integration odoo tap multi company support odoo tap enterprise integration odoo tap payment automation odoo tap merchant dashboard odoo tap key configuration odoo tap gateway settings odoo tap card authorization odoo tap payment capture odoo tap link generation odoo tap pay now button odoo tap email notification odoo tap invoice creation odoo tap payment tracking odoo tap payment security odoo tap accounting sync odoo tap financial transaction odoo tap backend setup odoo tap frontend payment odoo tap company wise setup odoo tap user access control odoo tap refund management odoo tap transaction approval odoo tap invoice posting odoo tap branch wise configuration odoo tap payment report odoo tap dashboard analytics odoo tap customer experience odoo tap best payment plugin odoo tap acquirer app odoo tap advanced settings odoo tap easy configuration odoo tap secure checkout odoo tap mobile payment odoo tap online transaction odoo tap integration tool odoo tap payment module for odoo sh",
    "description": """Integrate Tap Payment with your Odoo system to enable seamless, secure, and automated online transactions. This module allows businesses to accept payments via Tap, manage refunds, and track transactions directly from the Odoo backend — ensuring a smooth and reliable payment experience.""",
    "version": "0.0.1",
    "depends": ['payment', 'account', 'website_sale', 'sale_management'],
    "application": True,
    "data": [
        "data/payment_method_data.xml",
        "data/payment_provider_tap_data.xml",
        "views/payment_provider_views.xml",
    ],
    'post_init_hook': 'post_init_hook',
    'uninstall_hook': 'uninstall_hook',
    'assets': {
        'web.assets_frontend': [
            "sh_tap_payment/static/src/js/payment_form.js",
        ],
    },
    "images": ["static/description/background.gif", ],
    "auto_install": True,
    "application" : True,
    "installable": True,
    "price": 47,
    "currency": "EUR"
}
