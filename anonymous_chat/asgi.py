import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
import Chat_Api.routing  # 👈 make sure this file exists

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'anonymous_chat.settings')

django_asgi_app = get_asgi_application()

application = ProtocolTypeRouter({
    "http": django_asgi_app,
    "websocket": AuthMiddlewareStack(
        URLRouter(
            Chat_Api.routing.websocket_urlpatterns
        )
    ),
})