from .base import *

DEBUG = True

STATICFILES_STORAGE = 'django.contrib.staticfiles.storage.StaticFilesStorage'

# Email prints to terminal instead of sending
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Session expires when browser closes
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
SESSION_COOKIE_AGE = 3600
