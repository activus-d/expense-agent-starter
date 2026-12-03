"""Settings for a local, single-user learning app. Don't deploy these as they are."""

from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
# override=True rereads .env when the server reloads, so a new connection
# string takes effect without stopping the server.
load_dotenv(BASE_DIR / ".env", override=True)

SECRET_KEY = "local-tutorial-key-not-for-production"
DEBUG = True
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]

INSTALLED_APPS = ["tracker"]
MIDDLEWARE = [
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
]
ROOT_URLCONF = "expense_agent.urls"
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
        "OPTIONS": {"context_processors": ["django.template.context_processors.request"]},
    }
]
WSGI_APPLICATION = "expense_agent.wsgi.application"

# Django doesn't manage a database here. The app talks to MongoDB with PyMongo.
DATABASES = {}
USE_TZ = True
