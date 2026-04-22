from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('a-propos/', views.a_propos, name='a_propos'),
    path('article/<int:article_id>/', views.detail_article, name='detail_article'),
]
