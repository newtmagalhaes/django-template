"""
WSGI and ASGI config for project project.

It exposes the WSGI or ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import logging
import os

from django.core.asgi import get_asgi_application
from django.core.wsgi import get_wsgi_application

_APP_USE_ASYNC = bool(os.environ.setdefault('APP_USE_ASYNC', ''))
_SETTINGS = os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')

_logger = logging.getLogger(__name__)

if _APP_USE_ASYNC:
    _logger.info(f'Using async application with {_SETTINGS}')
    application = get_asgi_application()
else:
    _logger.info(f'Using sync application with {_SETTINGS}')
    application = get_wsgi_application()
