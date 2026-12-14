from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Book, Address, Publisher, Author
from django.db.models import Q, Count, Sum, Avg, Max, Min, OuterRef, Subquery
from .forms import BookForm
from .models import Student, Student2, Address2, PhotoItem
from .forms import StudentForm, Student2Form, PhotoItemForm

from django.contrib.auth.decorators import login_required


def index2(request, val1=0):  # add the view function (index2)
 return HttpResponse("value1 = " + str(val1))


def viewbook(request, bookId):
 # assume that we have the following books somewhere (e.g. database)
 book1 = {'id': 123, 'title': 'Continuous Delivery', 'author': 'J. Humble and D. Farley'}
 book2 = {'id': 456, 'title': 'Secrets of Reverse Engineering', 'author': 'E. Eilam'}
 targetBook = None
 if book1['id'] == bookId: targetBook = book1
 if book2['id'] == bookId: targetBook = book2
 context = {'book': targetBook}  # book is the variable name accessible by the template
 return render(request, 'bookmodule/show.html', context)

def index(request):
  return render(request, "bookmodule/index.html")


def list_books(request):
 return render(request, 'bookmodule/list_books.html')


def viewbook(request, bookId):
 return render(request, 'bookmodule/one_book.html')


def aboutus(request):
 return render(request, 'bookmodule/aboutus.html')


def links(request):  # lab5 task1
 return render(request, "bookmodule/links.html " )

def formatting(request):  # lab5 task2
 return render(request, "bookmodule/formatting.html " )


def listing(request): # lab5 task3
 return render(request, 'bookmodule/listing.html')

def tables(request): # lab5 task4
 return render(request, 'bookmodule/tables.html')

def __getBooksList(): # lab6 task2
 book1 = {'id': 12344321, 'title': 'Continuous Delivery', 'author': 'J.Humble and D. Farley'}
 book2 = {'id': 56788765, 'title': 'Reversing: Secrets of Reverse Engineering', 'author': 'E. Eilam'}
 book3 = {'id': 43211234, 'title': 'The Hundred-Page Machine Learning Book', 'author': 'Andriy Burkov'}
 return [book1, book2, book3]

def search(request):# lab6
 if request.method == "POST":
  string = request.POST.get('keyword').lower()
  isTitle = request.POST.get('option1')
  isAuthor = request.POST.get('option2')

  # Now filter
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

  return render(request, 'bookmodule/bookList.html',{'books': newBooks})

 # This is for opening the search form (GET)
 return render(request, 'bookmodule/search.html')

def addbook(request):# lab7
 mybook = Book(title='Continuous Delivery', author='J.Humble and D. Farley', edition=1)
 mybook.save()

def simple_query(request):# lab7
 mybooks = Book.objects.filter(title__icontains='D')  # <- multiple objects
 return render(request, 'bookmodule/bookList.html', {'books': mybooks})

def complex_query(request):#lab7 task4
 mybooks = books = Book.objects.filter(author__isnull=False).filter(title__icontains='system').filter(
  edition__gte=2).exclude(price__lte=100)[:10]
 if len(mybooks) >= 1:
  return render(request, 'bookmodule/bookList.html', {'books': mybooks})
 else:
  return render(request, 'bookmodule/index.html')


#lab 8:

def task1(request):
 mybooks = Book.objects.filter(price__lte=80)
 return render(request, 'bookmodule/bookList.html', {'books': mybooks})


def task2(request):
 mybooks = Book.objects.filter(
  Q(edition__gt=3) &
  (Q(title__icontains='qu') | Q(author__icontains='qu'))
 )
 return render(request, 'bookmodule/bookList.html', {'books': mybooks})


def task3(request):
 mybooks = Book.objects.filter(
  Q(edition__lte=3) &
  ~(Q(title__icontains='qu') | Q(author__icontains='qu'))
 )
 return render(request, 'bookmodule/bookList.html', {'books': mybooks})


def task4(request):
 mybooks = Book.objects.all().order_by('title')
 return render(request, 'bookmodule/bookList.html', {'books': mybooks})


def task5(request):
 result = Book.objects.aggregate(
  total_books=Count('id'),
  total_price=Sum('price'),
  average_price=Avg('price'),
  maximum_price=Max('price'),
  minimum_price=Min('price')
 )
 return render(request, 'bookmodule/lab8_aggregation.html', result)


def task7(request):
 students = Address.objects.annotate(
  student_count=Count('student')
 )
 return render(request, 'bookmodule/lab8t7.html',
               {'addresses': students})

#lab 9:

def lab9_task1(request):
 books = Book.objects.all()
 total_books = books.count()

 for book in books:
  book.percentage = (
   book.quantity / total_books * 100
   if total_books > 0 else 0
  )

 return render(request, 'bookmodule/lab9_task1.html',
               {'books': books})


def lab9_task2(request):
 publishers = Publisher.objects.annotate(
  total_stock=Sum('book__quantity')
 )

 return render(request, 'bookmodule/lab9_task2.html',
               {'publishers': publishers})


def lab9_task3(request):
 oldest_book = Book.objects.filter(
  publisher=OuterRef('pk')
 ).order_by('pubdate')

 publishers = Publisher.objects.annotate(
  oldest_title=Subquery(oldest_book.values('title')[:1]),
  oldest_date=Subquery(oldest_book.values('pubdate')[:1])
 )

 return render(request, 'bookmodule/lab9_task3.html',
               {'publishers': publishers})


def lab9_task4(request):
 publishers = Publisher.objects.annotate(
  average_price=Avg('book__price'),
  minimum_price=Min('book__price'),
  maximum_price=Max('book__price')
 )

 return render(request, 'bookmodule/lab9_task4.html',
               {'publishers': publishers})


def lab9_task5(request):
 publishers = Publisher.objects.annotate(
  highly_rated_count=Count(
   'book',
   filter=Q(book__rating__gte=4)
  )
 ).prefetch_related('book_set')

 return render(request, 'bookmodule/lab9_task5.html',
               {'publishers': publishers})


def lab9_task6(request):
 publishers = Publisher.objects.annotate(
  book_count=Count(
   'book',
   filter=Q(
    book__price__gt=50,
    book__quantity__lt=5,
    book__quantity__gte=1
   )
  )
 )

 return render(request, 'bookmodule/lab9_task6.html',
               {'publishers': publishers})

#lab 10 part1

def lab10_listbooks(request):
 books = Book.objects.all()
 return render(request, 'bookmodule/lab10_listbooks.html', {'books': books})


def lab10_addbook(request):
 if request.method == 'POST':
  title = request.POST.get('title')
  author = request.POST.get('author')
  price = request.POST.get('price')
  edition = request.POST.get('edition')
  quantity = request.POST.get('quantity')
  rating = request.POST.get('rating')

  Book.objects.create(
   title=title,
   author=author,
   price=price,
   edition=edition,
   quantity=quantity,
   rating=rating
  )

  return redirect('lab10_listbooks')

 return render(request, 'bookmodule/lab10_addbook.html')


def lab10_editbook(request, id):
 book = get_object_or_404(Book, id=id)

 if request.method == 'POST':
  book.title = request.POST.get('title')
  book.author = request.POST.get('author')
  book.price = request.POST.get('price')
  book.edition = request.POST.get('edition')
  book.quantity = request.POST.get('quantity')
  book.rating = request.POST.get('rating')

  book.save()

  return redirect('lab10_listbooks')

 return render(request, 'bookmodule/lab10_editbook.html',
               {'book': book})


def lab10_deletebook(request, id):
 book = get_object_or_404(Book, id=id)

 if request.method == 'POST':
  book.delete()
  return redirect('lab10_listbooks')

 return render(request, 'bookmodule/lab10_deletebook.html',
               {'book': book})


#lab 10 part2

# Task 1: List Books
def lab10_part2_listbooks(request):
    books = Book.objects.all()

    return render(request, 'bookmodule/lab10_part2_listbooks.html', {
        'books': books
    })


# Task 2: Add Book
def lab10_part2_addbook(request):

    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('lab10_part2_listbooks')

    else:
        form = BookForm()

    return render(request, 'bookmodule/lab10_part2_addbook.html', {
        'form': form
    })


# Task 3: Edit Book
def lab10_part2_editbook(request, id):

    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            return redirect('lab10_part2_listbooks')

    else:
        form = BookForm(instance=book)

    return render(request, 'bookmodule/lab10_part2_editbook.html', {
        'form': form,
        'book': book
    })


# Task 4: Delete Book
def lab10_part2_deletebook(request, id):

    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.delete()
        return redirect('lab10_part2_listbooks')

    return render(request, 'bookmodule/lab10_part2_deletebook.html', {
        'book': book
    })



# ==================================
# LAB 11 - TASK 1
# One-to-Many Relationship
# ==================================
@login_required
def lab11_task1_list(request):
    students = Student.objects.all()

    return render(
        request,
        'bookmodule/lab11_task1_list.html',
        {'students': students}
    )

@login_required
def lab11_task1_add(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('lab11_task1_list')

    else:
        form = StudentForm()

    return render(
        request,
        'bookmodule/lab11_task1_form.html',
        {'form': form, 'title': 'Add Student'}
    )

@login_required
def lab11_task1_edit(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('lab11_task1_list')

    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'bookmodule/lab11_task1_form.html',
        {'form': form, 'title': 'Edit Student'}
    )

@login_required
def lab11_task1_delete(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('lab11_task1_list')

    return render(
        request,
        'bookmodule/lab11_task1_delete.html',
        {'student': student}
    )


# ==================================
# LAB 11 - TASK 2
# Many-to-Many Relationship
# ==================================
@login_required
def lab11_task2_list(request):

    students = Student2.objects.all()

    return render(
        request,
        'bookmodule/lab11_task2_list.html',
        {'students': students}
    )

@login_required
def lab11_task2_add(request):

    if request.method == 'POST':
        form = Student2Form(request.POST)

        if form.is_valid():
            form.save()
            return redirect('lab11_task2_list')

    else:
        form = Student2Form()

    return render(
        request,
        'bookmodule/lab11_task2_form.html',
        {'form': form, 'title': 'Add Student'}
    )

@login_required
def lab11_task2_edit(request, id):

    student = get_object_or_404(Student2, id=id)

    if request.method == 'POST':
        form = Student2Form(
            request.POST,
            instance=student
        )

        if form.is_valid():
            form.save()
            return redirect('lab11_task2_list')

    else:
        form = Student2Form(instance=student)

    return render(
        request,
        'bookmodule/lab11_task2_form.html',
        {'form': form, 'title': 'Edit Student'}
    )

@login_required
def lab11_task2_delete(request, id):

    student = get_object_or_404(Student2, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('lab11_task2_list')

    return render(
        request,
        'bookmodule/lab11_task2_delete.html',
        {'student': student}
    )


# ==================================
# LAB 11 - TASK 3
# Image Handling
# ==================================
@login_required
def lab11_task3_list(request):

    items = PhotoItem.objects.all()

    return render(
        request,
        'bookmodule/lab11_task3_list.html',
        {'items': items}
    )

@login_required
def lab11_task3_add(request):

    if request.method == 'POST':
        form = PhotoItemForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()
            return redirect('lab11_task3_list')

    else:
        form = PhotoItemForm()

    return render(
        request,
        'bookmodule/lab11_task3_form.html',
        {'form': form, 'title': 'Add Image'}
    )

@login_required
def lab11_task3_edit(request, id):

    item = get_object_or_404(PhotoItem, id=id)

    if request.method == 'POST':
        form = PhotoItemForm(
            request.POST,
            request.FILES,
            instance=item
        )

        if form.is_valid():
            form.save()
            return redirect('lab11_task3_list')

    else:
        form = PhotoItemForm(instance=item)

    return render(
        request,
        'bookmodule/lab11_task3_form.html',
        {'form': form, 'title': 'Edit Image'}
    )

@login_required
def lab11_task3_delete(request, id):

    item = get_object_or_404(PhotoItem, id=id)

    if request.method == 'POST':
        item.delete()
        return redirect('lab11_task3_list')

    return render(
        request,
        'bookmodule/lab11_task3_delete.html',
        {'item': item}
    )


