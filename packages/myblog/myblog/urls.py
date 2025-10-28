"""
URL configuration for myblog project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include, re_path
from django.views.static import serve
from django.conf import settings
from django.conf.urls.static import static
from account.views import index,about
from account.views import custom_404_view, custom_500_view
urlpatterns = [
    path('thl/', admin.site.urls), path('user/', include('account.urls')),
    path('', index, name='home'),
    path('about.html', about, name='about'),
    path('post/', include('article.urls')),
    path('travel/', include('travel.urls')),
    re_path(r'mdeditor/', include('mdeditor.urls')),
]
handler404 = 'account.views.custom_404_view'  # 替换成实际视图路径
handler500 = 'account.views.custom_500_view'  # 替换成实际视图路径
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
