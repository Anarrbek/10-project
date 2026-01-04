from .models import Category


def categories_processor(request):
    # exclude categories with empty slug to avoid reverse URL errors
    return {'categories_list': Category.objects.exclude(slug='').order_by('name')}
