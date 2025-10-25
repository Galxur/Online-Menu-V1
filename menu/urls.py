from django.urls import path , include
from django.views.generic import CreateView

from .views import (MenuView, AddToCartView, UpdateCartItemView, RemoveFromCartView, CartView,
                    CreateFood, MenuDeleteView, MenuListView, MenuUpdateView, AddToCartFromCart,
                    AddAdditionalToCartItemView, ManageFoodAdditionalsView,DeleteAdditionalView,FoodOrderView,
                    CheckoutView, OrderDeleteView, OrderHistoryView,notfound, permanent_login)
from django.urls import path
app_name = 'menu'

urlpatterns = [
    # Menu views
    path('', MenuView.as_view(), name='menu'),

    path('create-new-food-new-food/', CreateFood.as_view(), name='create_menu_item'),
    path('list-menu/',MenuListView.as_view(), name='list-menu'),
    path('list-menu/delete/<int:pk>',MenuDeleteView.as_view(), name='list-menu-delete'),
    path('list-menu/update/<int:pk>',MenuUpdateView.as_view(), name='list-menu-update'),
    # Cart views
    path('cart/', CartView.as_view(), name='view_cart'),
    path('add-to-cart/<int:pk>/', AddToCartView.as_view(), name='add_to_cart'),
    path('update-cart/<int:pk>/', UpdateCartItemView.as_view(), name='update_cart'),
    path('remove-from-cart/<int:pk>/', RemoveFromCartView.as_view(), name='remove_from_cart'),

    path('cart/add-additional/<int:pk>/', AddAdditionalToCartItemView.as_view(), name='add_additional_to_cart_item'),
    path('add_to_cart_from_cart/<int:pk>',AddToCartFromCart.as_view(), name='add_to_cart_from_cart'),

    path('food-additional/<int:pk>/', ManageFoodAdditionalsView.as_view(), name='food-additional'),
    path('food-additional-wiwbakb-asknckasoqiwnp-aslnna/delete/<int:pk>',DeleteAdditionalView.as_view(),
         name='food-additional-delete'),

    path('food-orders-view/', FoodOrderView.as_view(), name='food-orders-view'),
    path('checkout/', CheckoutView.as_view(), name='checkout'),

    path('food-orders-view/delete/<int:pk>',OrderDeleteView.as_view(), name='delete-order'),

    path('order-history/', OrderHistoryView.as_view(), name='order-history'),

    path('not-found/', notfound , name='not-found'),

    path('permanent-login/<str:token>/', permanent_login, name='permanent-login'),

]