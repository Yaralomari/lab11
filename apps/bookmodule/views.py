from django.http import HttpResponse
from .models import Book
from django.db.models import Q
from django.db.models import Count
from .models import Book, Address
from .models import BookLab9
from .models import Publisher
from django.db.models.functions import Coalesce
from django.db.models import Avg, Min, Max, FloatField, Value

from .forms import BookForm

from django.shortcuts import render, redirect, get_object_or_404





def index(request):
    return render(request, "bookmodule/index.html")


def list_books(request):
    return render(request, "bookmodule/list_books.html")


def viewbook(request, bookId):
    return render(request, "bookmodule/one_book.html")


def aboutus(request):
    return render(request, "bookmodule/aboutus.html")

def links(request):
    return render(request, "books/html5/links.html")

def formatting(request):
    return render(request, "books/html5/formatting.html")

def listing(request):
    return render(request, "books/html5/listing.html")

def tables(request):
    return render(request, "books/html5/tables.html")

def __getBooksList():
    book1 = {'id':12344321, 'title':'Continuous Delivery', 'author':'J.Humble and D. Farley'}
    book2 = {'id':56788765,'title':'Reversing: Secrets of Reverse Engineering', 'author':'E. Eilam'}
    book3 = {'id':43211234, 'title':'The Hundred-Page Machine Learning Book', 'author':'Andriy Burkov'}
    return [book1, book2, book3]
def search(request):
    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')

        books = __getBooksList()
        newBooks = []

        for item in books:
            contained = False
            if isTitle and string in item['title'].lower():
                contained = True
            if not contained and isAuthor and string in item['author'].lower():
                contained = True

            if contained:
                newBooks.append(item)

        return render(request, 'bookmodule/bookList.html', {'books': newBooks})

    return render(request, 'bookmodule/search.html')

def lab8_task1(request):
    books = Book.objects.filter(Q(price__lte=80))
    return render(request, 'bookmodule/lab8_task1.html', {'books': books})

def lab8_task2(request):
    books = Book.objects.filter(
        Q(edition__gt=3) & (Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/lab8_task2.html', {'books': books})

def lab8_task3(request):
    books = Book.objects.filter(
        Q(edition__lte=3) & ~(Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/lab8_task3.html', {'books': books})

def lab8_task4(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'bookmodule/lab8_task4.html', {'books': books})

def lab8_task5(request):
    stats = Book.objects.aggregate(
        total_books=Count('id'),
        total_price=Sum('price'),
        avg_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price')
    )
    return render(request, 'bookmodule/lab8_task5.html', {'stats': stats})

def lab8_task7(request):
    data = Address.objects.annotate(num_students=Count('student'))
    return render(request, 'bookmodule/lab8_task7.html', {'data': data})



def lab9_task1(request):
    books = BookLab9.objects.all()

    total_quantity = sum(book.quantity for book in books)

    for book in books:
        if total_quantity > 0:
            book.availability_percentage = round((book.quantity / total_quantity) * 100)
        else:
            book.availability_percentage = 0

    return render(request, 'bookmodule/lab9_task1.html', {
        'books': books,
        'total_quantity': total_quantity,
    })


def lab9_task2(request):
    publishers = Publisher.objects.annotate(
        total_stock=Coalesce(Sum('booklab9__quantity'), 0)
    )

    return render(request, 'bookmodule/lab9_task2.html', {
        'publishers': publishers
    })

def lab9_task3(request):
    publishers = Publisher.objects.annotate(
        oldest_date=Min('booklab9__pubdate')
    )

    return render(request, 'bookmodule/lab9_task3.html', {
        'publishers': publishers
    })



def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Coalesce(Avg('booklab9__price'), Value(0.0), output_field=FloatField()),
        min_price=Coalesce(Min('booklab9__price'), Value(0.0), output_field=FloatField()),
        max_price=Coalesce(Max('booklab9__price'), Value(0.0), output_field=FloatField()),
    )

    return render(request, 'bookmodule/lab9_task4.html', {
        'publishers': publishers
    })

def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        high_rated_count=Count(
            'booklab9',
            filter=Q(booklab9__rating__gte=4)
        )
    )

    return render(request, 'bookmodule/lab9_task5.html', {
        'publishers': publishers
    })


def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        books_count=Count(
            'booklab9',
            filter=Q(
                booklab9__price__gt=50,
                booklab9__quantity__lt=5,
                booklab9__quantity__gte=1
            )
        )
    )

    return render(request, 'bookmodule/lab9_task6.html', {
        'publishers': publishers
    })

def list_books(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab9_part1/listbooks.html', {'books': books})



def addbook(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        price = request.POST.get('price')

        Book.objects.create(
            title=title,
            author=author,
            price=price
        )

        return redirect('/books/lab9_part1/listbooks')

    return render(request, 'bookmodule/lab9_part1/addbook.html')



def editbook(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.price = request.POST.get('price')
        book.save()

        return redirect('/books/lab9_part1/listbooks')

    return render(request, 'bookmodule/lab9_part1/editbook.html', {'book': book})


def deletebook(request, id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('/books/lab9_part1/listbooks')





def listbooks2(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab9_part2/listbooks.html', {'books': books})
def addbook2(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/books/lab9_part2/listbooks')
    else:
        form = BookForm()
    return render(request, 'bookmodule/lab9_part2/addbook.html', {'form': form})
def editbook2(request, id):
    book = Book.objects.get(id=id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('/books/lab9_part2/listbooks')
    else:
        form = BookForm(instance=book)

    return render(request, 'bookmodule/lab9_part2/editbook.html', {'form': form})
def deletebook2(request, id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('/books/lab9_part2/listbooks')