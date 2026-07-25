from django.shortcuts import render, redirect
from .forms import NameForm
from .models import UserName

def index(request):
    # последнее сохранённое имя 
    last_name = request.session.get('last_name', None)
    form = NameForm()
    return render(request, 'task3/index.html', {'form': form, 'last_name': last_name})

def greet(request):
    if request.method == 'POST':
        form = NameForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            # Сохраняем в базу
            UserName.objects.create(name=name)
            # Запоминаем имя в сессии
            request.session['last_name'] = name
            return redirect('index')
        else:
            # Если форма устое имя
            return render(request, 'task3/index.html', {'form': form})
    else:
        return redirect('index')