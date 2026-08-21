"""
BeautyFlow – Settings
Corrigé pour PythonAnywhere (hamzaboushib.pythonanywhere.com)
"""
from pathlib import Path
import os

# ──────────────────────────────────────────────────────────────────
# BASE_DIR pointe sur beautyflow_render/ (le dossier qui contient manage.py)
# settings.py se trouve dans beautyflow_render/beautyflow/settings.py
#   → parent   = beautyflow_render/beautyflow/
#   → parent.parent = beautyflow_render/          ← correct
# ──────────────────────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent.parent

# ── Sécurité ───────────────────────────────────────────────────────
SECRET_KEY = os.environ.get(
    'DJANGO_SECRET_KEY',
    'dev-insecure-key-DO-NOT-USE-in-production-change-me-now'
)

DEBUG = os.environ.get('DJANGO_DEBUG', '1') == '1'

# ── Hôtes autorisés ───────────────────────────────────────────────
# Inclut PythonAnywhere par défaut + toute valeur de la variable d'env
_default_hosts = 'hamzaboushib.pythonanywhere.com,127.0.0.1,localhost'
ALLOWED_HOSTS = [
    h.strip()
    for h in os.environ.get('DJANGO_ALLOWED_HOSTS', _default_hosts).split(',')
    if h.strip()
]

# ── Applications ──────────────────────────────────────────────────
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'accounts',
    'appcore',
]

# ── Middleware ────────────────────────────────────────────────────
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',   # doit être juste après Security
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'beautyflow.urls'

# ── Templates ─────────────────────────────────────────────────────
# BASE_DIR / 'templates' = beautyflow_render/templates/  ← contient auth/login.html
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'appcore.context_processors.app_context',
            ],
        },
    },
]

WSGI_APPLICATION = 'beautyflow.wsgi.application'

# ── Base de données ───────────────────────────────────────────────
# Priorité : variable DATABASE_URL (PostgreSQL production)
# Sinon : SQLite local (développement / PythonAnywhere)
_database_url = os.environ.get('DATABASE_URL', '')
if _database_url:
    try:
        import dj_database_url
        DATABASES = {
            'default': dj_database_url.parse(
                _database_url,
                conn_max_age=600,
                ssl_require=not DEBUG,
            )
        }
    except ImportError:
        # dj_database_url absent → SQLite de secours
        DATABASES = {
            'default': {
                'ENGINE': 'django.db.backends.sqlite3',
                'NAME': BASE_DIR / 'db.sqlite3',
            }
        }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }

# ── Validation des mots de passe ──────────────────────────────────
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# ── Internationalisation ──────────────────────────────────────────
LANGUAGE_CODE = 'fr-fr'
TIME_ZONE = 'Africa/Casablanca'
USE_I18N = True
USE_TZ = True

# ── Fichiers statiques ────────────────────────────────────────────
STATIC_URL = '/static/'
# Sources à collecter (les fichiers du projet avant collectstatic)
STATICFILES_DIRS = [BASE_DIR / 'static']
# Destination de collectstatic (servi par WhiteNoise ou PythonAnywhere)
STATIC_ROOT = BASE_DIR / 'staticfiles'
# WhiteNoise : compression + fingerprinting
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# ── Fichiers médias ───────────────────────────────────────────────
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# ── Modèle utilisateur personnalisé ──────────────────────────────
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
AUTH_USER_MODEL = 'accounts.User'

# ── Authentification ──────────────────────────────────────────────
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'dashboard'
LOGOUT_REDIRECT_URL = 'login'

# ── Email ─────────────────────────────────────────────────────────
EMAIL_BACKEND = os.environ.get(
    'DJANGO_EMAIL_BACKEND',
    'django.core.mail.backends.console.EmailBackend'
)

# ── CSRF ──────────────────────────────────────────────────────────
_csrf_default = 'https://hamzaboushib.pythonanywhere.com'
CSRF_TRUSTED_ORIGINS = [
    o.strip()
    for o in os.environ.get('DJANGO_CSRF_TRUSTED_ORIGINS', _csrf_default).split(',')
    if o.strip()
]

# ── Sécurité production (DEBUG=False) ─────────────────────────────
if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    SECURE_REFERRER_POLICY = 'same-origin'

# ── Constantes métier ─────────────────────────────────────────────
APP_NAME = 'BEAUTYFLOW'
DEFAULT_CURRENCY = 'MAD'
INACTIVITY_DAYS_DEFAULT = int(os.environ.get('INACTIVITY_DAYS_DEFAULT', '60'))
