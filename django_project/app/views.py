from django.shortcuts import render
from .models import UserGreeting

def index(request):
    greeting = None
    error_message = None

    if request.method == 'POST':
        name = request.POST.get('username', '').strip()

        if not name:
            error_message = "Ошибка: имя не может быть пустым!"
        else:
            UserGreeting.objects.create(name=name)
            greeting = f"Привет, {name}! Добро пожаловать!"

    return render(request, 'app/index.html', {
        'greeting': greeting,
        'error_message': error_message
    })
