"""
RiBhay Appointment Booking - settings.py
EDIT GUIDE: Yaha pe project-level settings hain.
- ALLOWED_HOSTS: jab live/deploy kro tab apna domain add karo
- SECRET_KEY: production me isko environment variable me daal dena, yaha mat rakhna
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------------------
# TERMUX / ANDROID FUSE FIX
# Termux ke FUSE filesystem me hard-link (os.link) support nahi hota, isliye
# media/image upload ke time "OSError: [Errno 95] Operation not supported"
# aata hai. Ye patch os.link ko shutil.copy se replace kar deta hai taaki
# ImageField / FileField uploads Termux storage (/storage/emulated/0/...) me
# bina error ke work karein. Isse safe rehne do, isko delete mat karna.
# ---------------------------------------------------------------------------
import shutil
try:
    os.link = lambda src, dst: shutil.copy(src, dst)
except Exception:
    pass

SECRET_KEY = 'django-insecure-change-this-key-before-deploying-ribhay-2026'

DEBUG = True

ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'appointments',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'ribhay_booking.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # EDIT: naye templates yahi 'templates' folder me daalo
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'ribhay_booking.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
# EDIT: naya CSS/JS/image yahi 'static' folder ke andar css/ js/ images/ me daalo
STATICFILES_DIRS = [BASE_DIR / 'static']

# EDIT: Developer photo jaise uploads yaha 'media' folder me save honge
MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
