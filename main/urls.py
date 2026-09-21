
from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.index, name='index'),
    path('catalog/', views.catalog, name='catalog'),
    path('exhibit/<int:pk>/', views.exhibit_detail, name='exhibit_detail'),
    path('search/', views.search, name='search'),
    path('exhibit/add/', views.add_exhibit, name='add_exhibit'),
    path('exhibit/<int:pk>/edit/', views.edit_exhibit, name='edit_exhibit'),
    path('exhibit/<int:pk>/delete/', views.delete_exhibit, name='delete_exhibit'),
    path('logout/', views.logout_view, name='logout'),
]