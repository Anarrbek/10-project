from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from django.db.models import Q
from django.utils.text import slugify
from .models import Category, Book
from .forms import BookForm


def index(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    # order books for stable pagination
    books = Book.objects.all().order_by('-id')

    # category filter
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        books = books.filter(category=category)

    # search
    q = request.GET.get('q')
    if q:
        books = books.filter(
            Q(title__icontains=q) | Q(author__icontains=q) | Q(description__icontains=q)
        )

    # audio filter: if ?audio=1 (or true/yes) show only books with audio files
    audio_flag = request.GET.get('audio')
    if audio_flag and str(audio_flag).lower() in ['1', 'true', 'yes']:
        books = books.filter(audio_file__isnull=False).exclude(audio_file='')

    # pagination
    page = request.GET.get('page', 1)
    paginator = Paginator(books, 8)
    try:
        books_page = paginator.page(page)
    except PageNotAnInteger:
        books_page = paginator.page(1)
    except EmptyPage:
        books_page = paginator.page(paginator.num_pages)

    return render(request, 'books/index.html', {'category': category, 'categories': categories, 'books': books_page, 'paginator': paginator, 'q': q})


def book_detail(request, slug):
    book = get_object_or_404(Book, slug=slug)
    return render(request, 'books/book_detail.html', {'book': book})


def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            book = form.save(commit=False)
            # generate unique slug from title
            base_slug = slugify(book.title, allow_unicode=True)
            slug = base_slug
            suffix = 1
            while Book.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{suffix}"
                suffix += 1
            book.slug = slug
            book.save()
            return redirect('book_detail', slug=book.slug)
        # form has errors, re-render with messages
        return render(request, 'books/add_book.html', {'form': form})
    else:
        form = BookForm()
        return render(request, 'books/add_book.html', {'form': form})
