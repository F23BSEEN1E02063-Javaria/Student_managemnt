# library/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import BookTransaction, Book

@receiver(post_save, sender=BookTransaction)
def update_book_availability(sender, instance, created, **kwargs):
    book = instance.book
    if created:  # New transaction = book issued
        if book.available_copies > 0:
            book.available_copies -= 1
            book.save()
    else:  # Transaction updated = book returned
        if instance.return_date:
            book.available_copies += 1
            book.save()
            instance.calculate_fine()
