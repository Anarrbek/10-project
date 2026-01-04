from django.core.management.base import BaseCommand
from books.models import Category, Book
from django.utils.text import slugify


class Command(BaseCommand):
    help = 'Seed the database with the main site categories and a few example books'

    def handle(self, *args, **options):
        # remove all existing books and categories to start fresh
        Book.objects.all().delete()
        Category.objects.all().delete()

        # create main categories as requested: Книги, Аудиокниги, История
        main = [
            ('Книги', 'books'),
            ('Аудиокниги', 'audiobooks'),
            ('История', 'history'),
        ]

        categories = {}
        for name, slug in main:
            cat = Category.objects.create(name=name, slug=slug)
            categories[slug] = cat

        # create a couple of example books in the 'Книги' category
        books_examples = [
            {
                'title': 'Пример: Повесть о Программисте',
                'author': 'И. Разработчик',
                'slug': 'example-programmer',
                'description': 'Короткая демонстрационная повесть для тестирования интерфейса.',
                'content': 'Здесь текст первой примерной книги. Добавьте реальный текст через админку.'
            },
            {
                'title': 'Пример: История технологий',
                'author': 'А. Историк',
                'slug': 'example-tech-history',
                'description': 'Короткое описание о развитии технологий.',
                'content': 'Текст примерной книги об истории технологий.'
            }
        ]

        for b in books_examples:
            Book.objects.create(
                title=b['title'],
                author=b['author'],
                slug=slugify(b['slug'], allow_unicode=True),
                category=categories['books'],
                description=b['description'],
                content=b['content']
            )

        self.stdout.write(self.style.SUCCESS('Seed completed: categories reset and sample books created.'))
