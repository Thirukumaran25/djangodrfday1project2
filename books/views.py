from django.shortcuts import render, redirect
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from .models import Book
from .serializers import BookSerializer
from .forms import BookForm

# HTML Views
def book_list(request):
    """
    Renders the HTML template with a list of all books.
    """
    books = Book.objects.all()
    return render(request, 'book_list.html', {'books': books})

def add_book(request):
    """
    Handles the form for adding a new book.
    """
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'add_book.html', {'form': form})

# DRF API ViewSet
class BookSearchViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows books to be searched by title and genre.
    """
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['title', 'genre']