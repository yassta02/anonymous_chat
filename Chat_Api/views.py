from django.shortcuts import render,redirect, get_object_or_404
from rest_framework import viewsets
from .models import Message,Room
from .serializers import RoomSerializer,MessageSerializer


from django.shortcuts import render, redirect, get_object_or_404
from .models import Room

def index(request):
    return render(request, 'index.html')


def join_room(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        room_code = request.POST.get('room')

        if not name or not room_code:
            return render(request, 'index.html', {'error': 'Please fill in all fields'})

        try:
            room = Room.objects.get(code=room_code)
        except Room.DoesNotExist:
            return render(request, 'index.html', {'error': 'Room does not exist'})

        # Save sender_name in session
        request.session['sender_name'] = name

        return redirect('chat-room', room_code=room_code)

    return redirect('index')


from django.shortcuts import render, get_object_or_404

def chat_room(request, room_code):
    # Get the room object
    room = get_object_or_404(Room, code=room_code)

    # Optionally get sender_name from session (set in index.html)
    sender_name = request.session.get('sender_name', 'Anonymous')

    messages = Message.objects.filter(Room_name=room).order_by('sent_at')
    return render(request, 'chat.html', {
        'room': room,
        'sender_name': sender_name,
        'messages': messages
    })
class RoomViewset(viewsets.ViewSet):
    queryset=Room.objects.all()
    serializer_class=RoomSerializer

class MessageViewset(viewsets.ViewSet):
    queryset=Message.objects.all()
    serializer_class=MessageSerializer


# Create your views here.
