


from django.conf import settings
from django.conf.urls.static import static


from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('auth_system.urls')),  # додаємо маршрут
    path('', include('booking_app.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)