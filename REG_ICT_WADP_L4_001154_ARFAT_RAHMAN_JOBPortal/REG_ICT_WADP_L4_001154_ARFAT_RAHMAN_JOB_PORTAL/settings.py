
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent

# Generate a more secure secret key
SECRET_KEY='django-insecure-arafat-rahman-jobportal-2026-secure-key-for-development-only-change-in-production'

# Development settings
DEBUG=True
ALLOWED_HOSTS=['localhost', '127.0.0.1', '0.0.0.0']

INSTALLED_APPS=[
 'django.contrib.admin',
 'django.contrib.auth',
 'django.contrib.contenttypes',
 'django.contrib.sessions',
 'django.contrib.messages',
 'django.contrib.staticfiles',
 'accounts',
 'jobs',
 'dashboard',
]

AUTH_USER_MODEL='accounts.User'

DATABASES={'default':{'ENGINE':'django.db.backends.sqlite3','NAME':BASE_DIR/'db.sqlite3'}}

MIDDLEWARE=[
 'django.middleware.security.SecurityMiddleware',
 'django.contrib.sessions.middleware.SessionMiddleware',
 'django.middleware.common.CommonMiddleware',
 'django.middleware.csrf.CsrfViewMiddleware',
 'django.contrib.auth.middleware.AuthenticationMiddleware',
 'django.contrib.messages.middleware.MessageMiddleware',
 'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF='REG_ICT_WADP_L4_001154_ARFAT_RAHMAN_JOB_PORTAL.urls'

WSGI_APPLICATION='REG_ICT_WADP_L4_001154_ARFAT_RAHMAN_JOB_PORTAL.wsgi.application'

TEMPLATES=[{
 'BACKEND':'django.template.backends.django.DjangoTemplates',
 'DIRS':[BASE_DIR/'templates'],
 'APP_DIRS':True,
 'OPTIONS':{'context_processors':[
  'django.template.context_processors.debug',
  'django.template.context_processors.request',
  'django.contrib.auth.context_processors.auth',
  'django.contrib.messages.context_processors.messages',
 ]},
}]

# Static files (CSS, JavaScript, Images)
STATIC_URL='/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Media files (User uploads)
MEDIA_URL='/media/'
MEDIA_ROOT=BASE_DIR/'media'

DEFAULT_AUTO_FIELD='django.db.models.BigAutoField'

# Additional development-friendly settings
LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/'
