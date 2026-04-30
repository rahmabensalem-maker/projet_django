from django.contrib import admin
from .models import Produit

@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ('nom', 'categorie', 'code_barre', 'date_creation')
    list_filter = ('categorie', 'date_creation')
    search_fields = ('nom', 'categorie', 'code_barre')
    ordering = ('-date_creation',)