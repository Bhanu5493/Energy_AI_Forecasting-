from django.urls import path
from . import views

urlpatterns = [

    # admin pages
    path('AdminLoginCheck/', views.admin_login, name='AdminLoginCheck'),
    path('adminhome/', views.admin_home, name='adminhome'),
    path('viewregisters/', views.view_registers, name='viewregisters'),
    path('RegisterUsersView/', views.view_registers, name='RegisterUsersView'),

    # user actions
    path('ActivaUsers/', views.ActivaUsers, name='ActivaUsers'),
    path('deactivate_user/', views.deactivate_user, name='deactivate_user'),
    path('delete_user/', views.delete_user, name='delete_user'),
]
