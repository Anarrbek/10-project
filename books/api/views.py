from rest_framework import viewsets, filters, permissions
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from ..models import Book, Category
from .serializers import BookDetailSerializer, CategoryListSerializer, CategoryDetailSerializer, BookListSerializer, BookCreateUpdateSerializer, CategoryCreateUpdateSerializer


# Allow full CRUD via API
from rest_framework import permissions as drf_permissions


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by('name')
    permission_classes = [drf_permissions.AllowAny]
    http_method_names = ['get', 'post', 'put', 'patch', 'delete', 'head', 'options']
    lookup_field = 'id'

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return CategoryDetailSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return CategoryCreateUpdateSerializer
        return CategoryListSerializer


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.select_related('category').all().order_by('-id')
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'author', 'description']
    permission_classes = [drf_permissions.AllowAny]
    http_method_names = ['get', 'post', 'put', 'patch', 'delete', 'head', 'options']
    lookup_field = 'id'

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return BookDetailSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return BookCreateUpdateSerializer
        return BookListSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        # Only apply filters for list action, not for retrieve
        if self.action == 'list':
            # filter by category slug
            category = self.request.query_params.get('category')
            if category:
                qs = qs.filter(category__slug=category)
            # optional filter to return only books that have audio
            audiobooks = self.request.query_params.get('audio')
            if audiobooks in ['1', 'true', 'yes']:
                qs = qs.filter(audio_file__isnull=False).exclude(audio_file='')
        return qs


