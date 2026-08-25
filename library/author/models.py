from django.db import models

class Author(models.Model):
    name = models.CharField(blank=True, max_length=20)
    surname = models.CharField(blank=True, max_length=20)
    patronymic = models.CharField(blank=True, max_length=20)
    books = models.ManyToManyField('book.Book', related_name='authors', blank=True)

    def __str__(self):
        return f"{self.surname} {self.name}".strip()