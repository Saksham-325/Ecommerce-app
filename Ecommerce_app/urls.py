from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('',views.home, name='home'),
    path('products/', views.product_list, name='products'),
    path('categories/', views.categories, name='categories'),
    path('search/', views.search, name='search'),
    path('about/',views.about,name='about'),
    path('cart/',views.cart,name='cart'),
    path('cart/add/<int:pk>/', views.add_to_cart, name='add_to_cart'),
    path('buy-now/<int:pk>/', views.buy_now, name='buy_now'),
    path('checkout/', views.checkout, name='checkout'),
    path('orders/<uuid:order_number>/pay/esewa/', views.esewa_start, name='esewa_start'),
    path('payments/esewa/return/', views.esewa_return, name='esewa_return'),
    path('orders/', views.order_history, name='order_history'),
    path('orders/<uuid:order_number>/', views.order_detail, name='order_detail'),
    path('orders/<uuid:order_number>/success/', views.order_success, name='order_success'),
    path('contacts/',views.contacts,name='contacts'),
    path('wishlist/',views.wishlist,name='wishlist'),
    path('profile/', views.profile, name='profile'),
    path('product/<int:pk>/',views.product_detail,name='product_detail'),
    path('signup/',views.signup,name='signup'),
    path('login/',auth_views.LoginView.as_view(template_name="Ecommerce_app/login.html",redirect_authenticated_user=True,),name="login",),
    path('logout/', auth_views.LogoutView.as_view(template_name="Ecommerce_app/logged_out.html"), name="logout"),
]


