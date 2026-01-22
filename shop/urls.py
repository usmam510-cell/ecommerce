from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_user, name='login'),
    path('register/', views.register, name='register'),
    path('products/', views.products, name='products'),
    path('cart/', views.cart, name='cart'),
    path('add/<int:id>/', views.add_to_cart),
    path('order/', views.place_order),
    path('orders/',views.my_orders,name='my_orders'),
    path('logout/', views.logout_user),
]