from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings
from .health import health

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("firstpos.urls")),
    path("accounts/", include("accounts.urls")),
    path("health", health),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
