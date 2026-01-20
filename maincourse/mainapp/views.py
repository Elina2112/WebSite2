from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect, HttpResponse
from .models import User, Note


def reg_page(request):
    if request.method == "GET":
        return render(request, "reg.html")
    else:
        data = request.POST
        username = data.get("username")
        first_name = data.get("first_name")
        last_name = data.get("last_name")
        email = data.get("email")
        password1 = data.get("password1")
        password2 = data.get("password2")

        if not username or not first_name or not last_name or not email or not password1 or not password2:
            return HttpResponse("<h3>Заполните все поля</h3>")

        if password1 != password2:
            return HttpResponse("<h3>Пароли должны совпадать</h3>")

        # Создаём пользователя
        user = User.objects.create_user(
            username=username,
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=password1
        )
        login(request, user)
        return redirect('notes')


def login_page(request):
    if request.method == "GET":
        return render(request, "login.html")
    else:
        data = request.POST
        username = data.get("username")
        password = data.get("password")

        if not username or not password:
            return HttpResponse("<h3>Заполните все поля</h3>")

        user = authenticate(request, username=username, password=password)
        if user is None:
            return HttpResponse("<h3>Неверный логин или пароль</h3>")

        login(request, user)
        return redirect('notes')


def logout_page(request):
    logout(request)
    return redirect('login')


def notes_page(request):
    if not request.user.is_authenticated:
        return redirect('login')

    user_notes = Note.objects.filter(user=request.user)
    return render(request, "notes.html", {'notes': user_notes})


def add_note_page(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == "GET":
        return render(request, "add_note.html")
    else:
        note_text = request.POST.get("note-text")
        if note_text:
            Note.objects.create(user=request.user, text=note_text)
        return redirect('notes')
