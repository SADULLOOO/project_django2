from django.shortcuts import render,redirect,get_object_or_404,HttpResponse
from.models import Book, Borrowing
from django.utils import timezone
from datetime import datetime

def book_list(request):
    book = Book.objects.all()
    borrow = Borrowing.objects.all()
    return render(request, 'library/book_list.html', {'books': book, 'borrows': borrow,'title':'Book list page!'})
    
def search_book(request):
    query = request.GET.get('q','')
    query = query.strip()
    if query:
        book = Book.objects.filter(title__icontains=query)
    else:
        book = Book.objects.all()

    return render(request, 'library/book_list.html', {'books': book,'title':'Book list page!'})

def create_book(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        photo = request.FILES.get('photo')

        Book.objects.create(
            title=title,
            author=author,
            photo=photo
        )
        return redirect('book_list')
        
    return render(request, 'library/create_book.html')

def update_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.is_available = request.POST.get('is_available')
        if request.FILES.get('photo'):
            book.photo = request.FILES.get('photo')
        book.save()
        return redirect('book_list')
    return render(request, 'library/update_book.html', {'books':book})

def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    book.delete()
    return redirect('book_list')

def create_borrowing(request, pk):

    book = get_object_or_404(Book, pk=pk)

    if not request.user.is_authenticated:
        return redirect('login_user')

    # Проверка доступности книги
    if not book.is_available:
        return HttpResponse('This book is not available now!')

    # Пользователь может брать максимум 2 книги
    active_borrowings = Borrowing.objects.filter(
        user=request.user,
        returned_at__isnull=True
    )

    if active_borrowings.count() >= 2:
        return HttpResponse('You cannot borrow more than 2 books!')

    if request.method == 'POST':

        due_date = request.POST.get('due_date')

        Borrowing.objects.create(
            user=request.user,
            book=book,
            due_date=due_date
        )

        # Книга становится недоступной
        book.is_available = False
        book.save()

        return redirect('book_list')

    return render(
        request,
        'library/create_borrowing.html',
        {'book': book}
    )


def return_book(request, pk):

    borrowing = get_object_or_404(Borrowing, pk=pk)

    borrowing.returned_at = timezone.now()
    borrowing.save()

    # Книга снова доступна
    borrowing.book.is_available = True
    borrowing.book.save()

    return redirect('book_list')


def update_borrowing(request, pk):

    borrowing = get_object_or_404(Borrowing, pk=pk)

    if request.method == 'POST':

        borrowing.due_date = request.POST.get('due_date')

        borrowing.save()

        return redirect('book_list')

    return render(
        request,
        'library/update_borrowing.html',
        {'borrow': borrowing}
    )
# Create your views here.
