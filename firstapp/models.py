from django.db import models
from django.contrib.auth.models import User 
   
class Topic(models.Model):
    name = models.CharField(max_length=200)

    def __str__ (self):
        return self.name

class Room(models.Model):
    host = models.ForeignKey(User, on_delete= models.SET_NULL, null = True )
    #topic = An input from the host or the moderators
    name = models.CharField(max_length=200)
    topic = models.ForeignKey(Topic, on_delete = models.SET_NULL, null = True)
    description = models.TextField(null = True, blank = True)
    #participants = []
    update = models.DateTimeField(auto_now= True, null= True)
    create = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return self.name

class Message(models.Model):
    user = models.ForeignKey(User, on_delete= models.CASCADE)           # 1 to n
    room = models.ForeignKey(Room, on_delete = models.CASCADE )

    message = models.TextField()
    updated = models.DateTimeField(auto_now = True)
    create = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return self.message






    

    
