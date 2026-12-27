from django.urls import path
from . import views

from django.contrib.auth import views as auth_views

urlpatterns = [path('', views.home, name = "Home"),
               path('registrationuser/', views.userRegister, name="userRegister"),
               path('login/', auth_views.LoginView.as_view(template_name = 'registration/login.html')),
               path('accounts/login/', auth_views.LoginView.as_view(template_name = 'registration/login.html')),  #for the login required functionality
               path('accounts/profile/', views.userProfile, name="profile"),
               path('logoutuser/', views.userLogout, name="userLogout"),
               path('room/<str:pk>/', views.room, name="Room"),
               path('room/<str:pk>/message/', views.create_message, name="createMessage"),
               path('room/<str:pk_room>/message/<str:pk_message>/edit/', views.editMessage, name = "editMessage"),
               path('create-room/' , views.createRoom, name= "createRoom" ),
               path('update-room/<str:pk>/', views.updateRoom, name="updateRoom"),
               path('delete-room/<str:pk>/', views.deleteRoom, name= "deleteRoom")]