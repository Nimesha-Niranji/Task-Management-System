"""Compatibility shim: keep using `config.settings` during reloads.

This file imports the development settings from the new
`config.settings` package so code or the dev server referencing
`config.settings` keeps working during the transition.
"""

from config.settings.dev import *
