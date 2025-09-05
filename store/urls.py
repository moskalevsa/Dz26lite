from django.urls import path
import store.views
from store.views import ProductListView, CartView, PruductMainView, ProductDetailView, cart
from store.views import ProductCreateView, ProductUpdateView, ProductDeleteView

app_name = 'store'

urlpatterns = [
    path( 'productsmain/', PruductMainView.as_view(), name = 'mainproducts'),
    path('products/', ProductListView.as_view(), name='product_list'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
    path('create_product/', ProductCreateView.as_view(), name = 'create_product'),
    path('update_project/<int:pk>/', ProductUpdateView.as_view(), name = 'update_product'),
    path('delete_project/<int:pk>/', ProductDeleteView.as_view(), name = 'delete_product'),
    path('cart/', store.views.cart, name='cart'),
    path('add-to-cart/<int:product_id>/', store.views.add_to_cart, name='add_to_cart'),
    path('cart/clear/', store.views.clear_cart, name='clear_cart'),
]
