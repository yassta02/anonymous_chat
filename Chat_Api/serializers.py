from rest_framework import serializers
from .models import *

class RoomSerializer(serializers.Serializer):
    class Meta:
        model=Room
        fields='__all__'
        extra_kwargs={'Code':{'required':True}}
        
class MessageSerializer(serializers.Serializer):
    Room_name=RoomSerializer(read_only=True)
    Room_id=serializers.PrimaryKeyRelatedField(
        queryset=Room.objects.all(),
        write_only=True,
        source='Room_name'
   )
    class Meta:
        model=Message
        fields=['Sender_name','Room_name','message_content','sent_at']
        
