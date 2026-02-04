from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Book, BookTransaction


@login_required
def book_list(request):
    books = Book.objects.all()
    transactions = BookTransaction.objects.filter(user=request.user)

    return render(request, 'book_list.html', {
        'books': books,
        'transactions': transactions
    })


@login_required
def issue_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    if book.available_copies > 0:
        BookTransaction.objects.create(
            user=request.user,
            book=book
        )
        book.available_copies -= 1
        book.save()

    return redirect('book_list')


@login_required
def return_book(request, trans_id):
    trans = get_object_or_404(BookTransaction, id=trans_id)

    if not trans.return_date:
        trans.return_date = timezone.now().date()
        trans.save()

        book = trans.book
        book.available_copies += 1
        book.save()

    return redirect('book_list')
