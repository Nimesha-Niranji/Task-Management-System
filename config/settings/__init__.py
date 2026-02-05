"""Settings package for multiple environments.

Use `config.settings.dev` during development and set
DJANGO_SETTINGS_MODULE=config.settings.prod in production.
"""

from pathlib import Path

__all__ = ["base", "dev", "prod"]
