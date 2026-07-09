import json

from asgiref.sync import sync_to_async
from channels.generic.websocket import AsyncWebsocketConsumer

from .models import ChatMessage, ChatRoom


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_id = self.scope["url_route"]["kwargs"]["room_id"]
        self.room_group_name = f"chat_{self.room_id}"
        self.user = self.scope["user"]

        if not self.user.is_authenticated:
            await self.close()
            return

        self.room = await sync_to_async(ChatRoom.objects.get)(id=self.room_id)

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name,
        )

        await self.accept()

        last_messages = await self.get_last_messages()

        for message in last_messages:
            await self.send(text_data=json.dumps(message))

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                "type": "chat_message",
                "username": "system",
                "message": f"{self.user.username} has joined the chat",
            },
        )

    async def disconnect(self, close_code):
        if hasattr(self, "room_group_name"):
            await self.channel_layer.group_discard(
                self.room_group_name,
                self.channel_name,
            )

    async def receive(self, text_data):
        data = json.loads(text_data)
        message = data.get("message", "").strip()

        if message:
            await self.save_message(message)

            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    "type": "chat_message",
                    "username": self.user.username,
                    "message": message,
                },
            )

    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            "username": event["username"],
            "message": event["message"],
        }))

    @sync_to_async
    def save_message(self, message):
        ChatMessage.objects.create(
            room=self.room,
            author=self.user,
            content=message,
        )

    @sync_to_async
    def get_last_messages(self):
        messages = (
            ChatMessage.objects
            .filter(room=self.room)
            .select_related("author")
            .order_by("-created")[:3]
        )

        messages = reversed(list(messages))

        return [
            {
                "username": message.author.username,
                "message": message.content,
            }
            for message in messages
        ]