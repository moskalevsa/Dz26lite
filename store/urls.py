from django.urls import path
import store.views
from store.views import ProductListView, CartView, PruductMainView, ProductDetailView

app_name = 'store'

urlpatterns = [
    path( 'productsmain/', PruductMainView.as_view(), name = 'mainproducts'),
    path('products/', ProductListView.as_view(), name='product_list'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
    path('cart/', CartView.as_view, name='cart'),
    path('add-to-cart/<int:product_id>/', store.views.add_to_cart, name='add_to_cart'),
    path('cart/clear/', store.views.clear_cart, name='clear_cart'),
]
