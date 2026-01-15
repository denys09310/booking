from django.shortcuts import render
from .models import Room
from booking_app.models import Room
from django.contrib.auth.decorators import login_required


def room_list(request):
    rooms = Room.objects.all()
    return render(request, 'room_list.html', {'rooms': rooms})
def room_page(request, room_id):
    room = Room.objects.get(id=room_id)
    return render(request, 'room_detail.html', {'room': room}) 

