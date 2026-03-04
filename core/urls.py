# core/urls.py
from django.contrib import admin
from django.urls import path
from portal.views import home  # Mengambil fungsi home dari portal

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'), # Menjadikan halaman utama menampilkan index.html
]