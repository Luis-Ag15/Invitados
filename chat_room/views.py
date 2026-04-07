from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import Http404
from .models import ChatRoom, Message
from .forms import CreateRoomForm


@login_required
def room_list(request):
    """Lista de salas de chat del usuario."""
    rooms = request.user.chat_rooms.all()
    return render(request, 'chat_room/room_list.html', {'rooms': rooms})


@login_required
def chat_room(request, room_id):
    """Vista de una sala de chat con historial de mensajes."""
    room = get_object_or_404(ChatRoom, id=room_id)

    # Verificar que el usuario es participante
    if not room.participants.filter(id=request.user.id).exists():
        raise Http404

    messages = room.messages.select_related('author').order_by('timestamp')[:100]
    participants = room.participants.all()

    return render(request, 'chat_room/chat_room.html', {
        'room': room,
        'messages': messages,
        'participants': participants,
    })


@login_required
def create_room(request):
    """Crear una nueva sala de chat."""
    if not (request.user.is_staff or request.user.is_superuser):
        raise Http404

    if request.method == 'POST':
        form = CreateRoomForm(request.POST, current_user=request.user)
        if form.is_valid():
            room = ChatRoom.objects.create(name=form.cleaned_data['name'])
            room.participants.add(request.user)  # Agregar al creador
            room.participants.add(*form.cleaned_data['participants'])
            return redirect('chat_room:chat_room', room_id=room.id)
    else:
        form = CreateRoomForm(current_user=request.user)

    return render(request, 'chat_room/create_room.html', {'form': form})


@login_required
def delete_room(request, room_id):
    """Eliminar una sala de chat."""
    if not (request.user.is_staff or request.user.is_superuser):
        raise Http404
        
    room = get_object_or_404(ChatRoom, id=room_id)
    if request.method == 'POST':
        room.delete()
        return redirect('chat_room:room_list')
    
    return redirect('chat_room:chat_room', room_id=room.id)
