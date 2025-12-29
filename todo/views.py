from django.shortcuts import render,redirect
from .models import ToDo

def index(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        if title:
            ToDo.objects.create(title=title)
        return redirect('todo:index')
    todos = ToDo.objects.all().order_by('-created_at')
    return render(request,'todo/index.html',{'todos':todos})