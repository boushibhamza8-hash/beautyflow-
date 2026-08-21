"""
WSGI config for BeautyFlow – PythonAnywhere deployment
"""
import os
import sys

# ── Ajouter le répertoire du projet au sys.path ──────────────────
# Ce chemin doit correspondre à l'emplacement réel sur PythonAnywhere
# Ex : /home/HAMZABOUSHIB/beautyflow_render
# Ajustez si votre dossier s'appelle différemment.
PROJECT_HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_HOME not in sys.path:
    sys.path.insert(0, PROJECT_HOME)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'beautyflow.settings')

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
