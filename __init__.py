# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.

from . import controllers
from . import models

# Import post_init_hook and uninstall_hook
from odoo.addons.payment import setup_provider, reset_payment_provider

def post_init_hook(env):
    setup_provider(env, 'tap')

def uninstall_hook(env):
    reset_payment_provider(env, 'tap')