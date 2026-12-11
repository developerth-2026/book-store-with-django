from django.urls import path
from . import views


urlpatterns = [
    path('' , views.home , name = 'home'),
    path('post_detail/<str:slug>/' , views.post_detail , name = 'post_detail'),
    path('profile/<int:pk>/' , views.profile , name = 'profile'),
    path('register/' , views.register, name = 'register'),
    path('login/' , views.user_login, name = 'user_login'),
    path('logout/' , views.user_logout, name = 'user_logout'),
    path('new/' , views.new, name = 'new'),
    path('post_delete/<int:pk>/' , views.post_delete, name = 'post_delete'),
    path('post_update/<int:pk>/' , views.post_update, name = 'post_update'),
    path("add/<int:pk>/",views.add_to_cart, name="add_to_cart"),
    path("cart/", views.cart_detail, name="cart_detail"),
    path('cart/remove/<int:pk>/',views.remove_one_from_cart,name='remove_one_from_cart'),
    path("cart/remove-all/<int:product_id>/",views.remove_from_cart,name="remove_from_cart"),
    path("cart/add-one/<int:product_id>/",views.add_one_to_cart,name="add_one_to_cart"),
    path("checkout/", views.checkout, name="checkout"),
    path('' , views.home , name = 'home'),
    path('post_detail/<str:slug>/' , views.post_detail , name = 'post_detail'),
    path('profile/<int:pk>/' , views.profile , name = 'profile'),
    path('category/<str:slug>/', views.category_detail, name='category_detail'),
]