from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from django.db.models import Q
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Produit


# ======================
# LISTE + RECHERCHE + TRI
# ======================
class ProduitListView(ListView):
    model = Produit
    template_name = 'produits/produit_list.html'
    context_object_name = 'produits'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()

        # 🔍 Recherche
        search_query = self.request.GET.get('search', '')
        if search_query:
            queryset = queryset.filter(
                Q(nom__icontains=search_query) |
                Q(categorie__icontains=search_query) |
                Q(code_barre__icontains=search_query) |
                Q(designation__icontains=search_query)
            )

        # 🔃 Tri
        sort_by = self.request.GET.get('sort', 'nom')

        if sort_by == 'categorie':
            queryset = queryset.order_by('categorie', 'nom')
        elif sort_by == 'code_barre':
            queryset = queryset.order_by('code_barre')
        else:
            queryset = queryset.order_by('nom')

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '')
        context['current_sort'] = self.request.GET.get('sort', 'nom')
        return context


# ======================
# DETAIL PRODUIT
# ======================
class ProduitDetailView(DetailView):
    model = Produit
    template_name = 'produits/produit_detail.html'
    context_object_name = 'produit'


# ======================
# CREATE PRODUIT
# ======================
class ProduitCreateView(CreateView):
    model = Produit
    template_name = 'produits/produit_form.html'
    fields = ['nom', 'categorie', 'code_barre', 'designation', 'image']
    success_url = reverse_lazy('produits:list')


# ======================
# UPDATE PRODUIT
# ======================
class ProduitUpdateView(UpdateView):
    model = Produit
    template_name = 'produits/produit_form.html'
    fields = ['nom', 'categorie', 'code_barre', 'designation', 'image']
    success_url = reverse_lazy('produits:list')


# ======================
# DELETE PRODUIT
# ======================
class ProduitDeleteView(DeleteView):
    model = Produit
    template_name = 'produits/produit_confirm_delete.html'
    success_url = reverse_lazy('produits:list')
class ProduitListView(LoginRequiredMixin, ListView):
    model = Produit
    template_name = 'produits/produit_list.html'
    context_object_name = 'produits'