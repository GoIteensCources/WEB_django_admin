from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.index, name='index'),
    path('article/<int:art_id>/', views.detail_article, name='detail_article'),
]
