
from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth import login

from users.forms import CustomUserForm

# Create your views here.
def register(request):
    if request.method =="POST":
        form = CustomUserForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save(commit=False)
            user.username = form.cleaned_data['email']
            # if 'image' in request.FILES:
            #         image = request.FILES['image']
            user.save()
            login(request,user)
            return redirect('homepage')
        else:
            messages.info(request, "Виникли помилки при заповненні форми")
    else:
        form = CustomUserForm()
    return render(request, "register.html", {"form": form})