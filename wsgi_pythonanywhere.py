"""
Fichier WSGI à copier dans l'onglet Web de PythonAnywhere.
Chemin typique sur PythonAnywhere :
  /var/www/hamzaboushib_pythonanywhere_com_wsgi.py

INSTRUCTIONS :
  1. Sur PythonAnywhere → Web → WSGI configuration file
  2. Remplacez HAMZABOUSHIB par votre vrai nom d'utilisateur PythonAnywhere
  3. Remplacez beautyflow_render par le nom réel de votre dossier projet
"""
import os
import sys

# ── Chemin vers le dossier qui contient manage.py ─────────────────
PROJECT_HOME = '/home/HAMZABOUSHIB/beautyflow_render'
if PROJECT_HOME not in sys.path:
    sys.path.insert(0, PROJECT_HOME)

# ── Variables d'environnement ──────────────────────────────────────
os.environ['DJANGO_SETTINGS_MODULE'] = 'beautyflow.settings'
os.environ['DJANGO_DEBUG'] = '0'  # Désactiver DEBUG en production

# ── IMPORTANT : définissez vos secrets via les variables d'env ─────
# Sur PythonAnywhere → Web → Environment Variables
# DJANGO_SECRET_KEY = votre-clé-secrète-longue-et-aléatoire
# DJANGO_DEBUG = 0
# DJANGO_ALLOWED_HOSTS = hamzaboushib.pythonanywhere.com
# DJANGO_CSRF_TRUSTED_ORIGINS = https://hamzaboushib.pythonanywhere.com

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
