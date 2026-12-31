"""
Django settings for auvert project.
"""

import os
from datetime import timedelta
from pathlib import Path
from juntagrico import defaults

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get('JUNTAGRICO_SECRET_KEY')

DEBUG = os.environ.get("JUNTAGRICO_DEBUG", 'False')=='True'

ALLOWED_HOSTS = ['my.auvert.ch','auvert.juntagrico.science', 'localhost',]

ADMINS = (
    ('Admin', os.environ.get('JUNTAGRICO_ADMIN_EMAIL')),
)
MANAGERS = ADMINS

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'simple': {'format': '[%(asctime)s] %(levelname)s %(message)s'}
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'simple',
        },
    },
    'loggers': {
        '': {
            'handlers': ['console'],
            'level': 'WARNING',
        },
    },
}

# Application definition

INSTALLED_APPS = [
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.sites',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'juntagrico.apps.JuntagricoAdminConfig',
    'auvert',
    'juntagrico',
    'import_export',
    'impersonate',
    'crispy_forms',
    'adminsortable2',
    'polymorphic',
    'crispy_bootstrap4',
    'django_select2',
    'djrichtextfield',
    'axes',
]

ROOT_URLCONF = 'auvert.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'APP_DIRS': True,
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'OPTIONS': {
            'context_processors': [
                'django.contrib.auth.context_processors.auth',
                'django.template.context_processors.debug',
                'django.template.context_processors.i18n',
                'django.template.context_processors.media',
                'django.template.context_processors.static',
                'django.template.context_processors.tz',
                'django.template.context_processors.request',
                'django.contrib.messages.context_processors.messages',
                'juntagrico.context_processors.vocabulary',
            ],
            'debug' : DEBUG,
        },
    },
]

WSGI_APPLICATION = 'auvert.wsgi.application'

# HTTP

MIDDLEWARE = [
    'django.middleware.common.CommonMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'juntagrico.middleware.RequirePasswordChangeMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'impersonate.middleware.ImpersonateMiddleware',
    'django.contrib.sites.middleware.CurrentSiteMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'axes.middleware.AxesMiddleware',
]

# Database
# https://docs.djangoproject.com/en/4.2/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': os.environ.get('JUNTAGRICO_DATABASE_ENGINE','django.db.backends.sqlite3'), 
        'NAME': os.environ.get('JUNTAGRICO_DATABASE_NAME','auvert.db'), 
        'USER': os.environ.get('JUNTAGRICO_DATABASE_USER'), #''junatagrico', # The following settings are not used with sqlite3:
        'PASSWORD': os.environ.get('JUNTAGRICO_DATABASE_PASSWORD'), #''junatagrico',
        'HOST': os.environ.get('JUNTAGRICO_DATABASE_HOST'), #'localhost', # Empty for localhost through domain sockets or '127.0.0.1' for localhost through TCP.
        'PORT': os.environ.get('JUNTAGRICO_DATABASE_PORT', False), #''', # Set to empty string for default.
    }
}

# Email

EMAIL_HOST = os.environ.get('JUNTAGRICO_EMAIL_HOST')
EMAIL_HOST_USER = os.environ.get('JUNTAGRICO_EMAIL_USER')
EMAIL_HOST_PASSWORD = os.environ.get('JUNTAGRICO_EMAIL_PASSWORD')
EMAIL_PORT = int(os.environ.get('JUNTAGRICO_EMAIL_PORT', '25'))
EMAIL_USE_TLS = os.environ.get('JUNTAGRICO_EMAIL_TLS', 'False')=='True'
EMAIL_USE_SSL = os.environ.get('JUNTAGRICO_EMAIL_SSL', 'False')=='True'

# Internationalization
# https://docs.djangoproject.com/en/4.2/topics/i18n/

LANGUAGE_CODE = 'de'
DJRICHTEXTFIELD_CONFIG = defaults.richtextfield_config(LANGUAGE_CODE)

TIME_ZONE = 'Europe/Zurich'

USE_I18N = True

USE_TZ = True

# If you set this to False, Django will not format dates, numbers and
# calendars according to the current locale.
USE_L10N = True

DATE_INPUT_FORMATS =['%d.%m.%Y']

# File Uploads

MEDIA_ROOT = 'media/'

# Static files (CSS, JavaScript, Images)
# django.contrib.staticfiles
# https://docs.djangoproject.com/en/4.2/howto/static-files/

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'static'

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage",
    },
}

# django.contrib.sites Settings

SITE_ID = 1


# django.contrib.auth Settings

AUTHENTICATION_BACKENDS = (
    'axes.backends.AxesStandaloneBackend',
    'juntagrico.util.auth.AuthenticateWithEmail',
)

LOGIN_REDIRECT_URL = "/"

# sicheres Passwort für Mitarbeiter:innen und Administrator:innen erzwingen
AUTH_PASSWORD_VALIDATORS = [{
    'NAME': 'juntagrico.password_validation.StaffOnlyPasswordValidator',
    'OPTIONS': {
        'validators': defaults.password_validators,
    },
}]

# Cookies nur über https senden (lokal mit DEBUG auch über http)
if not DEBUG:
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True


# axes Settings (Brute-Force-Schutz: IP nach 3 fehlgeschlagenen Logins für 30 Minuten sperren)

AXES_FAILURE_LIMIT = 3
AXES_COOLOFF_TIME = timedelta(minutes=30)
AXES_IPWARE_META_PRECEDENCE_ORDER = [
    'HTTP_X_FORWARDED_FOR',
    'REMOTE_ADDR',
]

# impersonate Settings

IMPERSONATE = {
    'REDIRECT_URL': '/my/profile',
    # nur Administrator:innen dürfen andere Personen imitieren
    'REQUIRE_SUPERUSER': True,
}


# crispy_form Settings

CRISPY_TEMPLATE_PACK = 'bootstrap4'


# import_export Settings

IMPORT_EXPORT_EXPORT_PERMISSION_CODE = 'view'


# juntagrico Settings

WHITELIST_EMAILS = []


def whitelist_email_from_env(var_env_name):
    email = os.environ.get(var_env_name)
    if email:
        WHITELIST_EMAILS.append(email.replace('@gmail.com', r'(\+\S+)?@gmail.com'))


if DEBUG is True:
    for key in os.environ.keys():
        if key.startswith("JUNTAGRICO_EMAIL_WHITELISTED"):
            whitelist_email_from_env(key)

ORGANISATION_NAME = "Genossenschaft auVert"
ORGANISATION_LONG_NAME = "Genossenschaft auVert"
ORGANISATION_ADDRESS = {"name":"Genossenschaft auVert", 
            "street" : "Speichergasse",
            "number" : "30",
            "zip" : "3150",
            "city" : "Schwarzenburg",
            "extra" : ""}
ORGANISATION_BANK_CONNECTION = {"PC" : "-",
            "IBAN" : "CH670851 8045 0143 1814 6",
            "BIC" : "-",
            "NAME" : "Bank Gantrisch Genossenschaft",
            "ESR" : ""}
SHARE_PRICE = "150"
REQUIRED_SHARES = 0
ENABLE_SHARES = False
REQUIRE_SUBSCRIPTION = True
# Mitgliedschaften (neu in juntagrico 2.1) werden nicht separat verwaltet
MEMBERSHIP = {'enable': False}
# keine automatischen E-Mails an Mitglieder bei (De-)Aktivierung von Abos (neu in juntagrico 2.1)
DISABLE_NOTIFICATIONS = ['subscription_activated', 'subscription_deactivated']
BYLAWS = "https://auvert.ch/wp-content/uploads/2022/05/20220214_Statuten-Genossenschaft-auVert.pdf"
BUSINESS_REGULATIONS = "https://auvert.ch/wp-content/uploads/2024/08/2024_Betriebsreglement-auVert.pdf"

CONTACTS = {
    "general": "info@auvert.ch"
}
ORGANISATION_WEBSITE = {
    'name': "www.auvert.ch",
    'url': "https://www.auvert.ch"
}
STYLES = {'static': ['auvert/css/customize.css']}

EMAIL_BACKEND='juntagrico.backends.email.EmailBackend'

# Staging
if os.environ.get('JUNTAGRICO_STAGING') == '1':
    # staging URL erlauben
    ALLOWED_HOSTS.append('auvert-staging.juntagrico.science')
    # E-Mails Deaktivieren
    EMAIL_BACKEND = "django.core.mail.backends.dummy.EmailBackend"
    # change background color
    STYLES['static'].append('css/staging.css')
    # Rechnungsmodul (juntagrico-billing) zum Testen aktivieren
    INSTALLED_APPS.insert(INSTALLED_APPS.index('juntagrico'), 'juntagrico_billing')
    BILLS_USERMENU = True
