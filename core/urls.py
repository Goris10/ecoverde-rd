from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('nosotros/', views.nosotros, name='nosotros'),
    path('consejos/', views.consejos, name='consejos'),
    path('articulos/', views.articulos, name='articulos'),
    path('articulos/<slug:slug>/', views.articulo_detalle, name='articulo_detalle'),
    path('especies/', views.especies, name='especies'),
    path('contacto/', views.contacto, name='contacto'),
    path('privacidad/', views.privacidad, name='privacidad'),
    path('creditos/', views.creditos, name='creditos'),
    path('login/', auth_views.LoginView.as_view(
        template_name='registration/login.html',
        redirect_authenticated_user=True,
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
