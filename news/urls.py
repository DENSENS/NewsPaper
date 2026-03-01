from django.urls import path
from . import views
from .views import NewsCreate, NewsUpdate, NewsDelete

urlpatterns = [
    path('news/', views.news_list, name='news_list'),
    path('news/search/', views.news_search, name='news_search'),
    path('news/<int:id>/', views.news_detail, name='news_detail'),
    path('news/create/', NewsCreate.as_view(), name='news_create'),
    path('news/<int:pk>/edit/', NewsUpdate.as_view(), name='news_edit'),
    path('news/<int:pk>/delete/', NewsDelete.as_view(), name='news_delete'),
]