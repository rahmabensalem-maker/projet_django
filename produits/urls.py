from django.urls import path
from . import views

app_name = 'produits'

urlpatterns = [
    path('', views.ProduitListView.as_view(), name='list'),
    path('ajouter/', views.ProduitCreateView.as_view(), name='add'),
    path('<int:pk>/', views.ProduitDetailView.as_view(), name='detail'),
    path('modifier/<int:pk>/', views.ProduitUpdateView.as_view(), name='edit'),
    path('supprimer/<int:pk>/', views.ProduitDeleteView.as_view(), name='delete'),
]