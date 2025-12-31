from django.shortcuts import render, redirect, get_object_or_404
from .models import Note

def note_list(request):
    notes = Note.objects.all().order_by('-created_at')
    return render(request, 'notes/note_list.html', {'notes': notes})


def add_note(request):
    if request.method == 'POST':
        Note.objects.create(
            title=request.POST['title'],
            content=request.POST['content']
        )
        return redirect('note_list')

    return render(request, 'notes/note_form.html')


def edit_note(request, id):
    note = get_object_or_404(Note, id=id)

    if request.method == 'POST':
        note.title = request.POST['title']
        note.content = request.POST['content']
        note.save()
        return redirect('note_list')

    return render(request, 'notes/note_form.html', {'note': note})


def delete_note(request, id):
    note = get_object_or_404(Note, id=id)
    note.delete()
    return redirect('note_list')
