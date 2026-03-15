from django.urls import path
from .views import home,about,contact,register,profile
from django.contrib.auth.views import LoginView,LogoutView
urlpatterns = [
    path('',home,name='home'),
    path('about/',about,name='about'),
    path('contact/',contact,name='contact'),
    path('register/',register,name='register'),
    path('profile/',profile,name='profile'),
    path('login/',LoginView.as_view(template_name='login.html'),name='login'),
    path('logout/', LogoutView.as_view(template_name='logout.html'), name='logout')


]