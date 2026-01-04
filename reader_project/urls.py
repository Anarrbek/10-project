from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('books.urls')),
    path('api/', include('books.api.urls')),
]

# Try to wire Swagger UI if drf_yasg is installed; fail silently otherwise
try:
    from drf_yasg.views import get_schema_view
    from drf_yasg import openapi
    from rest_framework import permissions

    schema_view = get_schema_view(
        openapi.Info(
            title="Reader Project API",
            default_version='v1',
            description="API для электронных и аудио книг",
        ),
        public=True,
        permission_classes=(permissions.AllowAny,),
    )

    urlpatterns += [
        path('api/docs/', schema_view.with_ui('swagger', cache_timeout=None), name='schema-swagger-ui'),
        path('api/swagger.json', schema_view.without_ui(cache_timeout=None), name='schema-json'),
    ]
except Exception:
    # drf_yasg (or deps) not installed — skip swagger routes
    pass

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
