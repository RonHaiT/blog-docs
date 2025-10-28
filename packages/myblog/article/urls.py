from django.urls import path, include, re_path
from .views import *
from account.views import update_log_view
urlpatterns = [
    path('post_list.html', post_list, name='post_list'),
    path('<int:pk>.html', post_detail, name='post_detail'),
    path('tags.html', tag_list, name='tag_list'),
    path('categories.html', category_list, name='category_list'),
    path('category/<str:category_name>.html', category_detail, name='category_detail'),
    path('tag/<str:tag_name>.html', tag_detail, name='tag_detail'),
    path('updatelog.html', update_log_view, name='update_log'),
]
