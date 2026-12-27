from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.db.models import Q
from .models import Room, Message, Topic
from .forms import RoomForm, MessageForm
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

def home(request):
    # q is the search parameter that I derived from the dynamic url routing
    q = request.GET.get('q')

    # List of all topics to chose from,
    topics = Topic.objects.all()

    room_count = len(Room.objects.all())

    # if the user is searching, filter the result accordingly  else show all the rooms
 
    # Search logic- show the rooms where the room topic at least contains q  OR the name atleast contains q OR description at least contains q 
    if q != None:
        rooms = Room.objects.filter(
            Q(topic__name__icontains = q) |    #  i have filtered the rooms for which topic name at least contains q. topic__name is a superset of q
            Q(name__icontains = q)       |     #  OR filter the rooms for which room name atleast contains q
            Q(description__icontains = q))
        
        room_count =  rooms.count()            # using rooms.count() works faster than len(rooms)                                             
    
    else:                                      
        rooms = Room.objects.all()             # if q == None, that is the user searches without providing q, show all rooms.
        
        room_count = rooms.count()                  
    
    infos = {'rooms': rooms, 'topics':topics, 'room_count': room_count }
    return render(request,'firstapp/home.html', infos )

def userRegister(request):

    form = UserCreationForm()

    if request.method == 'POST':
        form = UserCreationForm(request.method)
        if form.is_valid():
            form.save()
            return redirect('Home')
        
    infos = {'form': form}
    return render(request, 'firstapp/userlogin_form.html', infos )

def userLogging(request, input_u, input_p):  
    meta_user = authenticate(username = input_u , password = input_p)
    
    if meta_user is None:
        form = AuthenticationForm()
        infos = {'form': form, 'message': 'Please enter a correct username and password. Note that both fields may be case-sensitive.'}  
        return render(request, 'registration/login.html', infos)

    login(request, meta_user)
    user_id = request.user.id
    return redirect("profile", user_id)

def userLogout(request):
    logout(request)

    return redirect('Home')

def room(request, pk):

    room = Room.objects.get(id=pk)
    messages = Message.objects.filter(room = room)

    infos = {'room':room,
             'messages':messages}
        
    return render(request,'firstapp/room.html', infos)

@login_required()      # For creating a message in a room, login is required.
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

@login_required()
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

@login_required()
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

@login_required()
def updateRoom(request, pk):
    room_e = Room.objects.get( id = pk )
    print(room_e)
    form = RoomForm(instance = room_e)

    if request.method == "POST":
        form = RoomForm(request.POST, instance = room_e)
        if form.is_valid():
            form.save()
            return redirect('Room', pk)

    infos = {'form': form}
    return render(request,'firstapp/room_form.html', infos)

@login_required()
def deleteRoom(request, pk):

    room_rm = Room.objects.get(id = pk)

    if request.method == 'POST':
        room_rm.delete()
        return redirect('Home')

    return render(request, 'firstapp/delete_room.html' )

@login_required()
def userProfile(request):

    if request.user.is_authenticated:
        current_user = request.user

        infos = {'current_user': current_user}
        return render(request, 'firstapp/userprofile.html', infos)

    else:
        return redirect('Home')

    
