# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.

# Tap API URLs
TAP_API_URL = 'https://api.tap.company/v2/'

# Status mapping - Map Tap status codes to Odoo transaction states
STATUS_MAPPING = {
    'draft': [],
    'pending': ['INITIATED', 'PENDING', 'IN_PROGRESS'],
    'authorized': ['AUTHORIZED'],
    'done': ['CAPTURED', 'CHARGED', 'SUCCEEDED'],
    'cancel': ['CANCELLED', 'VOID', 'VOIDED'],
    'error': ['FAILED', 'DECLINED', 'RESTRICTED', 'EXPIRED'],
    'refunded': ['REFUNDED', 'PARTIALLY_REFUNDED'],
}

# Supported currencies
SUPPORTED_CURRENCIES = [
    'KWD', 'SAR', 'BHD', 'AED', 'OMR', 'QAR',
    'USD', 'EUR', 'GBP', 'EGP', 'JOD'
]

# Default payment method codes
DEFAULT_PAYMENT_METHOD_CODES = {'tap'}
