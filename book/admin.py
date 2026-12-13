from django.contrib import admin
from . import models

@admin.register(models.Book)
class BookAdmin(admin.ModelAdmin):
    exclude = ('views',)

# from book.models import Book

# admin.site.register(Book)