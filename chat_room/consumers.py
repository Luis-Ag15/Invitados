import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth.models import User


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_id = self.scope['url_route']['kwargs']['room_id']
        self.room_group_name = f'chat_{self.room_id}'
        self.user = self.scope['user']

        if self.user.is_anonymous:
            await self.close()
            return

        # Verificar que el usuario es participante de la sala
        is_participant = await self.check_participant()
        if not is_participant:
            await self.close()
            return

        # Unirse al grupo de la sala
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()

    async def disconnect(self, close_code):
        # Salir del grupo de la sala
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        data = json.loads(text_data)
        message_content = data.get('message', '').strip()

        if not message_content:
            return

        # Guardar mensaje en la base de datos
        message = await self.save_message(message_content)

        # Enviar mensaje a todo el grupo
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message_content,
                'username': self.user.username,
                'timestamp': message.timestamp.strftime('%H:%M'),
            }
        )

    async def chat_message(self, event):
        # Enviar mensaje al WebSocket
        await self.send(text_data=json.dumps({
            'message': event['message'],
            'username': event['username'],
            'timestamp': event['timestamp'],
        }))

    @database_sync_to_async
    def check_participant(self):
        from .models import ChatRoom
        return ChatRoom.objects.filter(
            id=self.room_id,
            participants=self.user
        ).exists()

    @database_sync_to_async
    def save_message(self, content):
        from .models import ChatRoom, Message
        room = ChatRoom.objects.get(id=self.room_id)
        return Message.objects.create(
            room=room,
            author=self.user,
            content=content
        )
