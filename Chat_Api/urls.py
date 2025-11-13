from django.urls import include,path
from rest_framework import routers
from .views import RoomViewset,MessageViewset,chat_room,index,join_room
from django.conf import settings
from django.conf.urls.static import static
import os
router=routers.DefaultRouter()
router.register(r'rooms',RoomViewset,basename='room')
router.register(r'messages',MessageViewset,basename='message')

urlpatterns=[
    path('home/', index, name='index'),  # Home page
    path('join/', join_room, name='join_room'),
    path('home/chat/<str:room_code>/', chat_room, name='chat-room'),
    path('homepage',include(router.urls))


]
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=os.path.join(settings.BASE_DIR, 'Chat_Api/static'))