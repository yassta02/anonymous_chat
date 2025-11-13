from django.db import models
from django.contrib.auth.models import User


class Room(models.Model):
    Name=models.CharField(max_length=20,help_text='Enter the room name : ',unique=True)
    code=models.CharField(max_length=50,help_text='Enter the room code : ',unique=True)
    created_at=models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name='Room'
        verbose_name_plural='Rooms'

class Message(models.Model):
    Sender_name=models.CharField(max_length=50)
    Room_name=models.ForeignKey(Room,on_delete=models.CASCADE, related_name='Messages')
    message_content=models.TextField(help_text='Send a message...')
    sent_at=models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering=['sent_at']
        verbose_name='Message'
        verbose_name_plural='Messages'

# Create your models here.