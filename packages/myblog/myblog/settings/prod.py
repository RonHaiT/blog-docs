from .base import *
import os

DEBUG = False
ALLOWED_HOSTS = ['127.0.0.1', 'localhost', 'doc.ronhai.com', 'www.ronhai.com', 'ronhai.com',]

STATIC_URL = '/static/'  # 静态文件 URL
STATIC_ROOT = '/home/rh/www/myblog/staticfiles'

MEDIA_URL = '/media/'  # 媒体文件 URL
MEDIA_ROOT = '/home/rh/www/myblog/uploads'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'bdev',
        'USER': 'along',
        'PASSWORD': 'Pythl.com',
        'HOST': '127.0.0.1',  # 或者 MySQL 容器的 IP 地址
        'PORT': 3306,
        'OPTIONS': {
            'charset': 'utf8mb4',
        }
    }
}
