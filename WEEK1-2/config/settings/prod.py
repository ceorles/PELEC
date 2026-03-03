from .base import *

DEBUG = True

ALLOWED_HOSTS = ['pythonanywhere.ceorles.com']


DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'ceorlesite',
        'USER': 'ceorles',
        'PASSWORD': 'ceorles123',
        'HOST': 'http://127.0.0.1:8000/',
        'PORT': '5432',
    }
}