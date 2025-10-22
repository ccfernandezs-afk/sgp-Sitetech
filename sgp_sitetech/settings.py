import os
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.0/howto/deployment/checklist/

# !!! IMPORTANTE !!!
# Esta es la contraseña de tu proyecto. Mantenla secreta.
SECRET_KEY = 'django-insecure-@tu-secret-key-aqui!' # (Puedes dejar la que ya tenías)

# --- ESTA ES LA CORRECCIÓN ---
# Debe estar en True para el servidor de desarrollo
DEBUG = True

# Hosts permitidos para desarrollo
ALLOWED_HOSTS = ['127.0.0.1', 'localhost']
# --- FIN DE LA CORRECCIÓN ---


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Mis aplicaciones
    'projects.apps.ProjectsConfig',
    'users.apps.UsersConfig',
    
    # (Opcional recomendado)
    # 'crispy_forms',
    # 'crispy_bootstrap5',
]

# (Opcional recomendado)
# CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
# CRISPY_TEMPLATE_PACK = "bootstrap5"

# --- CORRECCIÓN DE MIDDLEWARE (E408, E409, E410) ---
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware', # Habilitado
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware', # Habilitado
    'django.contrib.messages.middleware.MessageMiddleware', # Habilitado
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
# --- FIN DE LA CORRECCIÓN ---

ROOT_URLCONF = 'sgp_sitetech.urls'

# --- CORRECCIÓN DE TEMPLATES (E402, E404, W411) ---
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request', # Habilitado
                'django.contrib.auth.context_processors.auth', # Habilitado
                'django.contrib.messages.context_processors.messages', # Habilitado
            ],
        },
    },
]
# --- FIN DE LA CORRECCIÓN ---

WSGI_APPLICATION = 'sgp_sitetech.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.0/ref/settings/#databases

# --- CORRECCIÓN DE BASE DE DATOS (MySQL) ---
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql', # Motor MySQL
        'NAME': 'sgp_sitetech_db',
        
        # El usuario que usas para HeidiSQL (comúnmente 'root')
        'USER': 'root', 
        
        # !!! PON TU CONTRASEÑA DE MYSQL AQUÍ !!!
        'PASSWORD': '12345', 
        
        'HOST': 'localhost',
        'PORT': '3306', # Puerto de MySQL
    }
}
# --- FIN DE LA CORRECCIÓN ---


# Password validation
# https://docs.djangoproject.com/en/5.0/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    # ... (puedes dejar los validadores que vienen por defecto) ...
]

# Modelo de Usuario Personalizado
AUTH_USER_MODEL = 'users.CustomUser'


# Internationalization
# https://docs.djangoproject.com/en/5.0/topics/i18n/

LANGUAGE_CODE = 'es-cl'
TIME_ZONE = 'America/Santiago'
USE_I18N = True
USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.0/howto/static-files/

STATIC_URL = 'static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'static'),
]

# Media files (Archivos subidos por el usuario: PDFs, Fotos)
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# URLs de Login
LOGIN_REDIRECT_URL = 'dashboard' # A donde ir después de login
LOGOUT_REDIRECT_URL = 'login' # A donde ir después de logout
LOGIN_URL = 'login'

# Default primary key field type
# https://docs.djangoproject.com/en/5.0/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'