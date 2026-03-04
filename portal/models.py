from django.db import models

class Analis(models.Model):
    nama = models.CharField(max_length=100)
    spesialisasi = models.CharField(max_length=100) # Contoh: XAU/USD Specialist
    pengalaman = models.IntegerField(help_text="Dalam satuan tahun")
    win_rate = models.DecimalField(max_digits=5, decimal_places=2)
    total_sinyal = models.IntegerField()
    profit_kumulatif = models.CharField(max_length=50) # Contoh: +$240K
    bio_singkat = models.TextField()
    foto = models.ImageField(upload_to='analis_photos/', blank=True, null=True)

    def __clstr__(self):
        return self.nama
    
class NasabahVIP(models.Model):
    nama_lengkap = models.CharField(max_length=200)
    nomor_whatsapp = models.CharField(max_length=20)
    email = models.EmailField()
    pengalaman_trading = models.CharField(max_length=50, choices=[
        ('Pemula', 'Pemula'),
        ('Menengah', 'Menengah'),
        ('Ahli', 'Ahli'),
    ])
    modal_rencana = models.CharField(max_length=100)
    tanggal_daftar = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nama_lengkap} - {self.nomor_whatsapp}"