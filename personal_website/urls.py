from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),  # <-- This exact line MUST be here for the admin to work!
    path('', include('tutorials.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)