from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from .models import Book
from .forms import BookForm

@login_required
def book_detail(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    return render(request, 'book/book_detail.html', {'book': book})

@login_required
@permission_required('is_staff', raise_exception=True)
def create_a_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save()
            messages.success(request, "Book created successfully!")
            return redirect('book:book_detail', book_id=book.id)
    else:
        form = BookForm()
    return render(request, 'book/create_a_book.html', {'form': form})

@login_required
def list_of_books(request):
    books = Book.objects.all()
    name = request.GET.get('name')
    author = request.GET.get('author')

    if name:
        books = books.filter(name__icontains=name)
    if author:
        books = books.filter(authors__surname__icontains=author)

    return render(request, 'book/list_of_books.html', {'books': books})

@login_required
@permission_required('is_staff', raise_exception=True)
def ordered_books_by_user(request, user_id):
    return redirect(f"/orders/?user={user_id}")