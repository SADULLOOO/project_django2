from django.db import models
from django.contrib.auth.models import User

class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)

    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    photo = models.ImageField(upload_to='book/', null=True, blank=True)

    def __str__(self):
        return self.title

class Borrowing(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='borrowings'
    )

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='borrowings'
    )

    borrowed_at = models.DateTimeField(auto_now_add=True)

    due_date = models.DateField()

    returned_at = models.DateTimeField(
        null=True,
        blank=True
    )

    

# Create your models here.
