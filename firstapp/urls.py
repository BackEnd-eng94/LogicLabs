from django.urls import path
from . import views

urlpatterns = [path('', views.home, name = "Home"),
               path('registrationuser/', views.userRegister, name="userRegister"),
               path('room/<str:pk>/', views.room, name="Room"),
               path('room/<str:pk>/message/', views.create_message, name="createMessage"),
               path('room/<str:pk_room>/message/<str:pk_message>/edit/', views.editMessage, name = "editMessage"),
               path('create-room/' , views.createRoom, name= "createRoom" ),
               path('update-room/<str:pk>/', views.updateRoom, name="updateRoom"),
               path('delete-room/<str:pk>/', views.deleteRoom, name= "deleteRoom")]