from django.urls import path
from booking_app import views

urlpatterns = [
    path('', views.room_list, name='home'),
    path('room/<int:room_id>/', views.room_page, name='room_detail'),
]

