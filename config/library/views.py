from django.shortcuts import render, redirect
from .models import Book

def list_books(request):
    books = Book.objects.all()
    return render(request, 'list.html', {'books': books})

def create_book(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        Book.objects.create(title=title, author=author)
        return redirect('/')
    
    return render(request, 'create.html')

def delete_book(request,id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('/')

def mark_read(request, id):
    book = Book.objects.get(id=id)
    book.read = True
    book.save()
    return redirect('/')
