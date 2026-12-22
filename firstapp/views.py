from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Room, Message, Topic
from .forms import RoomForm, MessageForm

# rooms = [{'id':1 , 'name': "Python classroom" }, {'id': 2, 'name': "Collaborations"}, {'id': 3, 'name': "Developers"}]

def home(request):
    q = request.GET.get('q')
    topics = Topic.objects.all()
    
    if q != None:
        rooms = Room.objects.filter(topic__name = q)  #Room model manager could be used for multiple commands, .all(), .filter(), .orderby(value1, -value2) 
    else:
        rooms = Room.objects.all()
    infos = {'rooms': rooms, 'topics':topics}
    return render(request,'firstapp/home.html', infos )

def room(request, pk):

    room = Room.objects.get(id=pk)
    messages = Message.objects.filter(room = room)

    infos = {'room':room,
             'messages':messages}
        
    return render(request,'firstapp/room.html', infos)

def create_message(request, pk):

    room = Room.objects.get( id = pk )
    message_form = MessageForm()
    if request.method == "POST":
        message_form = MessageForm(request.POST)
        if message_form.is_valid():
            message = message_form.save(commit = False)
            message.room = room
            message_form.save()

            return redirect('Room', pk = pk)

    infos = {'message_form': message_form}
    return render(request,'firstapp/message_form.html', infos)

def editMessage(request, pk_message, pk_room):

    message_e = Message.objects.get(id = pk_message)
    message_form = MessageForm(instance = message_e)

    if request.method == "POST":
        message_form = MessageForm(request.POST, instance = message_e)
        if message_form.is_valid():
            message_form.save()
            return redirect('Room', pk_room)

    infos = {'message_form': message_form}

    return render(request, 'firstapp/message_form.html', infos )


def createRoom(request):
    form = RoomForm()
    if request.method == "POST":
        print(request.POST)
        form = RoomForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('Home')

    infos = {'form': form }
    return render(request,'firstapp/room_form.html', infos)

def updateRoom(request, pk):
    room_e = Room.objects.get( id = pk )
    print(room_e)
    form = RoomForm(instance = room_e)

    if request.method == "POST":
        form = RoomForm(request.POST, instance = room_e)
        if form.is_valid():
            form.save()

    infos = {'form': form}
    return render(request, 'firstapp/room_form.html', infos)

def deleteRoom(request, pk):

    room_rm = Room.objects.get(id = pk)

    if request.method == 'POST':
        room_rm.delete()
        return redirect('Home')


    return render(request, 'firstapp/delete_room.html' )

