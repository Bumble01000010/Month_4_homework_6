from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.utils import timezone
from book.models import  Book
from book.forms import BookForm

def about_me_view(request):
    if request.method == 'GET':
        return HttpResponse('I am Batman')

def favorite_authors_view(request):
    if request.method == 'GET':
        return HttpResponse('My favorite arthurs are John Ronald Reuel Tolkien and Ray Bradbury')

def show_date_time_view(request):
    if request.method == 'GET':
        local_now = timezone.localtime(timezone.now())
        date_D_M_Y_format = local_now.strftime('%d.%m.%Y')
        time_H_M_S_format = local_now.strftime('%H:%M:%S')
        return HttpResponse(f'Today is {date_D_M_Y_format} and the time is {time_H_M_S_format}')

def book_list_view(request):
    if request.method == 'GET':
        book_list = Book.objects.all().order_by('-id')
    return render(request, 'book_list.html', {'book_list': book_list})

def book_detail_view(request, id):
    if request.method == 'GET':
        book_id = get_object_or_404(Book, id=id)
    return render(request, 'book_detail.html', {'book_id': book_id})

def create_book_view(request):
    if request.method == 'POST':
        form_obj = BookForm(request.POST, request.FILES)
        if form_obj.is_valid():
            form_obj.save()
            return redirect('/book_list/')
    else:
        form_obj = BookForm()

    return render(request, 'create_book.html', {'form': form_obj})

def update_book_view(request, id):
    book_id = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        form_obj = BookForm(request.POST, request.FILES, instance=book_id)
        if form_obj.is_valid():
            form_obj.save()
            return redirect('/book_list/')
    else:
        form_obj = BookForm(instance=book_id)
    return render(request, 'update_book.html', {'form': form_obj, 'book_id': book_id})

def delete_book_view(request, id):
    book_id = get_object_or_404(Book, id=id)
    book_id.delete()
    return redirect('/book_list/')