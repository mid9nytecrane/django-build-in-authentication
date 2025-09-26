from django.urls import path
from . import views 


urlpatterns = [
    path('', views.index, name='index'),
    path('signup-page/', views.signup_func, name='signup'),
    path('login/', views.login_func, name='myapp_login'),
    path('logout/', views.logout_func, name='logout'),
]
