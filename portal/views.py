import requests
from django.shortcuts import render, redirect
from .models import Analis, NasabahVIP
from django.contrib import messages

# Ganti dengan data Bot Anda
TELEGRAM_TOKEN = "8631705651:AAGyOXBBsYoTCTmEcZ06IHjuA8JnHkDkjp4"
TELEGRAM_CHAT_ID = "7851316544"

def kirim_notif_telegram(pesan):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    data = {"chat_id": TELEGRAM_CHAT_ID, "text": pesan, "parse_mode": "HTML"}
    try:
        requests.post(url, data=data)
    except Exception as e:
        print(f"Gagal kirim Telegram: {e}")

def home(request):
    if request.method == "POST":
        nama = request.POST.get('nama')
        whatsapp = request.POST.get('whatsapp')
        email = request.POST.get('email')
        pengalaman = request.POST.get('pengalaman')
        modal = request.POST.get('modal')

        # 1. Simpan ke Database
        NasabahVIP.objects.create(
            nama_lengkap=nama,
            nomor_whatsapp=whatsapp,
            email=email,
            pengalaman_trading=pengalaman,
            modal_rencana=modal,
        )

        # 2. Format Pesan Notifikasi
        pesan_notif = (
            f"🔥 <b>NASABAH VIP BARU!</b> 🔥\n\n"
            f"👤 <b>Nama:</b> {nama}\n"
            f"📱 <b>WhatsApp:</b> {whatsapp}\n"
            f"📧 <b>Email:</b> {email}\n"
            f"📊 <b>Pengalaman:</b> {pengalaman}\n"
            f"💰 <b>Rencana Modal:</b> {modal}\n\n"
            f"<i>Segera hubungi nasabah ini untuk konversi!</i>"
        )

        # 3. Kirim ke Telegram
        kirim_notif_telegram(pesan_notif)

        messages.success(request, "Pendaftaran berhasil! Tim kami akan menghubungi Anda.")
        return redirect('home')

    daftar_analis = Analis.objects.all()
    return render(request, 'portal/index.html', {'analis': daftar_analis})