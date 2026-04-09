from django.shortcuts import render, HttpResponse

# Create your views here.
def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def awal(request):
    return HttpResponse("Berhasil di install")

def home(request):
    context = {
        'title': 'Home'
    }
    return render(request, 'home.html', context)


def kontak(request):
    message = None
    if request.method == 'POST':
        nama = request.POST.get('nama')
        email = request.POST.get('email')
        nomor = request.POST.get('nomor')
        pesan = request.POST.get('pesan')

        # Di sini bisa simpan ke database atau kirim email jika diperlukan
        message = f"Terima kasih {nama}, kami akan menghubungi Anda di {nomor} segera."

    return render(request, 'kontak.html', {'message': message})