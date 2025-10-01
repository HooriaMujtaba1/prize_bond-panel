from .base import *
# dev specific overrides
DEBUG = True
ALLOWED_HOSTS = ['localhost', '127.0.0.1']
AUTH_USER_MODEL = "accounts.AdminUser"
