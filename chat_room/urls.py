from django.urls import path
from . import views

app_name = 'chat_room'

urlpatterns = [
    path('', views.room_list, name='room_list'),
    path('crear/', views.create_room, name='create_room'),
    path('sala/<int:room_id>/', views.chat_room, name='chat_room'),
    path('sala/<int:room_id>/borrar/', views.delete_room, name='delete_room'),
]
