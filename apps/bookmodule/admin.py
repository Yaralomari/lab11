from django.contrib import admin
from .models import Student, Address
from .models import BookLab9, Author, Publisher

admin.site.register(BookLab9)
admin.site.register(Author)
admin.site.register(Publisher)
admin.site.register(Student)
admin.site.register(Address)