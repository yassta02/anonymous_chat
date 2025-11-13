import json
from channels.generic.websocket import AsyncWebsocketConsumer
from asgiref.sync import sync_to_async
from django.utils import timezone
from .models import Room, Message

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_code = self.scope["url_route"]["kwargs"]["room_code"]
        self.room_group_name = f"chat_{self.room_code}"

        # ✅ Check if room exists
        room_exists = await self.room_exists(self.room_code)
        if not room_exists:
            await self.close(code=4000)
            return

        # Join the room
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()

        # Optional: notify room
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                "type": "chat_message",
                "message": f"🔗 Someone joined room {self.room_code}",
                "sender": "System"
            }
        )

    async def disconnect(self, close_code):
        if hasattr(self, "room_group_name"):
            await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    async def receive(self, text_data):
        try:
            data = json.loads(text_data)
            message = data.get("message")
            sender = data.get("sender", "Anonymous")

            if not message:
                return

            # ✅ Save to database
            await self.save_message(self.room_code, sender, message)

            # ✅ Send to everyone in room
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    "type": "chat_message",
                    "message": message,
                    "sender": sender,
                }
            )

        except Exception as e:
            print(f"⚠️ Error in receive(): {e}")

    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            "message": event["message"],
            "sender": event["sender"],
        }))

    @sync_to_async
    def room_exists(self, room_code):
        return Room.objects.filter(code=room_code).exists()

    @sync_to_async
    def save_message(self, room_code, sender, message):
        try:
            room = Room.objects.get(code=room_code)
            Message.objects.create(
                Sender_name=sender,
                Room_name=room,
                message_content=message,
            )
        except Room.DoesNotExist:
            print(f"⚠️ Room {room_code} does not exist.")
