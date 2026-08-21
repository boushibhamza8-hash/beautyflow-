# Guide de déploiement BeautyFlow sur PythonAnywhere

## Étapes rapides

### 1. Uploader le projet
```bash
# Via l'onglet Files de PythonAnywhere, uploader beautyflow_render.zip
# Puis dans une console Bash :
cd /home/HAMZABOUSHIB
unzip beautyflow_render.zip
# Le projet doit être dans /home/HAMZABOUSHIB/beautyflow_render/
```

### 2. Créer un virtualenv
```bash
mkvirtualenv --python=python3.10 beautyflow
# Ou si déjà créé :
workon beautyflow
```

### 3. Installer les dépendances
```bash
cd /home/HAMZABOUSHIB/beautyflow_render
pip install -r requirements.txt
```

### 4. Configurer l'application Web
- Onglet **Web** → **Add a new web app**
- Choisir : **Manual configuration** (pas Django)
- Version Python : **3.10** (ou 3.11)

### 5. Configurer le WSGI
- Onglet **Web** → **WSGI configuration file** (lien cliquable)
- Remplacer tout le contenu par le contenu de `pythonanywhere/wsgi_pythonanywhere.py`
- Adapter `HAMZABOUSHIB` et `beautyflow_render` si nécessaire

### 6. Configurer les fichiers statiques
Dans l'onglet **Web** → **Static files** :
```
URL       : /static/
Directory : /home/HAMZABOUSHIB/beautyflow_render/staticfiles
```
```
URL       : /media/
Directory : /home/HAMZABOUSHIB/beautyflow_render/media
```

### 7. Configurer le Virtualenv
- Onglet **Web** → **Virtualenv** :
  `/home/HAMZABOUSHIB/.virtualenvs/beautyflow`

### 8. Variables d'environnement
Dans l'onglet **Web** → **Environment Variables** :
```
DJANGO_SECRET_KEY = votre-clé-secrète-longue-minimum-50-caractères
DJANGO_DEBUG = 0
DJANGO_ALLOWED_HOSTS = hamzaboushib.pythonanywhere.com
DJANGO_CSRF_TRUSTED_ORIGINS = https://hamzaboushib.pythonanywhere.com
```

### 9. Migrations et données initiales
```bash
workon beautyflow
cd /home/HAMZABOUSHIB/beautyflow_render
python manage.py migrate --noinput
python manage.py collectstatic --noinput
python manage.py createsuperuser  # créer l'admin initial
```

### 10. Recharger l'application
- Onglet **Web** → bouton **Reload**
- Tester : https://hamzaboushib.pythonanywhere.com/login/

## Dépannage

### TemplateDoesNotExist
Vérifier que le WSGI pointe bien sur `/home/HAMZABOUSHIB/beautyflow_render`
(le dossier qui contient `manage.py`, pas son parent)

### 500 Error
Consulter les logs : onglet **Web** → **Error log**

### Static files 404
Vérifier que `collectstatic` a bien été exécuté :
```bash
ls /home/HAMZABOUSHIB/beautyflow_render/staticfiles/
```

### Page de connexion blanche
Vérifier CSRF_TRUSTED_ORIGINS inclut `https://hamzaboushib.pythonanywhere.com`
