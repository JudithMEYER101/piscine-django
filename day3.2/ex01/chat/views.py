from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView, ListView

from .models import ChatRoom


class ChatRoomListView(ListView):
    model = ChatRoom
    template_name = "chat/rooms.html"
    context_object_name = "rooms"


class ChatRoomDetailView(LoginRequiredMixin, DetailView):
    model = ChatRoom
    template_name = "chat/room.html"
    context_object_name = "room"