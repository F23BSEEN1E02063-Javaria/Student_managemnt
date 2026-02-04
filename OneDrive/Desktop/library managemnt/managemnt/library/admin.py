from django.contrib import admin
from .models import Book, BookTransaction

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'total_copies', 'available_copies')
    search_fields = ('title', 'author')

@admin.register(BookTransaction)
class BookTransactionAdmin(admin.ModelAdmin):
    list_display = ('book', 'user', 'issue_date', 'return_date', 'fine')
    list_filter = ('issue_date', 'return_date')
    search_fields = ('book__title', 'user__username')
