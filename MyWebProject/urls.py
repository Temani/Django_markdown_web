
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.urls import register_converter

class UnicodeSlugConverter:
    # \w כולל אותיות יוניקוד, ספרות וקו תחתון; הוספנו גם מינוס
    regex = r'[-\w]+'
    def to_python(self, value): return value
    def to_url(self, value): return value

register_converter(UnicodeSlugConverter, 'uslug')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include("app.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
