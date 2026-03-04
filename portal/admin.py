from django.contrib import admin
from .models import Analis, NasabahVIP # Update import ini

@admin.register(NasabahVIP)
class NasabahVIPAdmin(admin.ModelAdmin):
    list_display = ('nama_lengkap', 'nomor_whatsapp', 'email', 'tanggal_daftar')
    search_fields = ('nama_lengkap', 'nomor_whatsapp')