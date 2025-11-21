import os
import sys

# Proje ve Uygulama İsimleri
PROJECT_NAME = "okul_kulupleri"
APP_NAME = "anket"


def create_file(path, content):
    """Dosya oluşturma yardımcısı"""
    # Klasör yolu yoksa oluştur (garanti olsun)
    directory = os.path.dirname(path)
    if directory and not os.path.exists(directory):
        os.makedirs(directory)

    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())  # Başındaki/sonundaki boşlukları temizle
    print(f"Oluşturuldu: {path}")


def create_structure():
    print("Kurulum başlıyor...")

    # Ana proje klasörünü oluştur
    if not os.path.exists(PROJECT_NAME):
        os.makedirs(PROJECT_NAME)

    # Çalışma dizinini proje klasörüne değiştir
    os.chdir(PROJECT_NAME)

    # Uygulama ve alt klasörleri oluştur
    if not os.path.exists(APP_NAME):
        os.makedirs(APP_NAME)
        os.makedirs(os.path.join(APP_NAME, "migrations"))
        os.makedirs(os.path.join(APP_NAME, "templates", APP_NAME))

    # Medya klasörü
    if not os.path.exists("media"):
        os.makedirs("media")

    # --- 1. MANAGE.PY ---
    create_file("manage.py", f"""
#!/usr/bin/env python
import os
import sys

def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', '{PROJECT_NAME}.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Django kurulu mu? 'pip install django' komutunu deneyin."
        ) from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
""")

    # --- 2. SETTINGS.PY ---
    # İç klasörü oluştur (proje ayarları için)
    if not os.path.exists(PROJECT_NAME):
        os.makedirs(PROJECT_NAME)

    create_file(os.path.join(PROJECT_NAME, "__init__.py"), "")

    create_file(os.path.join(PROJECT_NAME, "settings.py"), f"""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'django-insecure-demo-key-for-student-project'
DEBUG = True
ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    '{APP_NAME}',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = '{PROJECT_NAME}.urls'

TEMPLATES = [
    {{
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {{
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        }},
    }},
]

WSGI_APPLICATION = '{PROJECT_NAME}.wsgi.application'

DATABASES = {{
    'default': {{
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }}
}}

LANGUAGE_CODE = 'tr-tr'
TIME_ZONE = 'Europe/Istanbul'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
""")

    # --- 3. URLS.PY (ANA) ---
    create_file(os.path.join(PROJECT_NAME, "urls.py"), f"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('{APP_NAME}.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
""")

    # --- 4. WSGI.PY ---
    create_file(os.path.join(PROJECT_NAME, "wsgi.py"), f"""
import os
from django.core.wsgi import get_wsgi_application
os.environ.setdefault('DJANGO_SETTINGS_MODULE', '{PROJECT_NAME}.settings')
application = get_wsgi_application()
""")

    # --- 5. UYGULAMA DOSYALARI ---
    create_file(os.path.join(APP_NAME, "__init__.py"), "")
    create_file(os.path.join(APP_NAME, "migrations", "__init__.py"), "")

    # MODELS.PY
    create_file(os.path.join(APP_NAME, "models.py"), """
from django.db import models

class Ogrenci(models.Model):
    KULUP_SECENEKLERI = [
        ('Yapay Zeka', 'Yapay Zeka Kulübü'),
        ('Robotik', 'Robotik ve Mekatronik'),
        ('Yabancı Dil', 'Yabancı Dil'),
        ('Gemi Bağları', 'Gemi Bağları'),
        ('Gemi Model', 'Gemi Maket Modelciliği'),
        ('Satranç', 'Satranç'),
        ('El Sanatları', 'El Sanatları'),
        ('Müzik', 'Müzik'),
        ('Fotoğrafçılık', 'Fotoğrafçılık'),
    ]

    ogrenci_no = models.CharField(max_length=20, unique=True, verbose_name="Öğrenci No")
    isim = models.CharField(max_length=50, verbose_name="İsim")
    soyisim = models.CharField(max_length=50, verbose_name="Soyisim")

    # Sorular (Her kategori için 2 soru)
    tekno_s1 = models.IntegerField(verbose_name="Kodlama/Yazılım İlgisi (1-5)")
    tekno_s2 = models.IntegerField(verbose_name="Robotik/Mekanik İlgisi (1-5)")

    el_s1 = models.IntegerField(verbose_name="İnce İşçilik/Maket İlgisi (1-5)")
    el_s2 = models.IntegerField(verbose_name="Düğüm/El Sanatları İlgisi (1-5)")

    dil_s1 = models.IntegerField(verbose_name="Yabancı Dil Öğrenme İsteği (1-5)")
    dil_s2 = models.IntegerField(verbose_name="Farklı Kültürlere Merak (1-5)")

    strat_s1 = models.IntegerField(verbose_name="Zeka Oyunları İlgisi (1-5)")
    strat_s2 = models.IntegerField(verbose_name="Planlama/Analiz Yeteneği (1-5)")

    sanat_s1 = models.IntegerField(verbose_name="Müzik/Enstrüman İlgisi (1-5)")
    sanat_s2 = models.IntegerField(verbose_name="Görsel Sanatlar/Fotoğraf İlgisi (1-5)")

    sertifika = models.FileField(upload_to='belgeler/', blank=True, null=True, verbose_name="Sertifika")

    tahmin_edilen_kulup = models.CharField(max_length=50, blank=True, choices=KULUP_SECENEKLERI)
    kayit_tarihi = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.ogrenci_no} - {self.isim} {self.soyisim}"
""")

    # FORMS.PY
    create_file(os.path.join(APP_NAME, "forms.py"), """
from django import forms
from .models import Ogrenci

class AnketForm(forms.ModelForm):
    class Meta:
        model = Ogrenci
        fields = [
            'ogrenci_no', 'isim', 'soyisim', 
            'tekno_s1', 'tekno_s2',
            'el_s1', 'el_s2',
            'dil_s1', 'dil_s2',
            'strat_s1', 'strat_s2',
            'sanat_s1', 'sanat_s2',
            'sertifika'
        ]
        widgets = {
            'ogrenci_no': forms.TextInput(attrs={'class': 'form-control'}),
            'isim': forms.TextInput(attrs={'class': 'form-control'}),
            'soyisim': forms.TextInput(attrs={'class': 'form-control'}),
            'sertifika': forms.FileInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            if field not in ['ogrenci_no', 'isim', 'soyisim', 'sertifika']:
                self.fields[field].widget = forms.NumberInput(attrs={'min': 1, 'max': 5, 'class': 'form-control'})
""")

    # VIEWS.PY
    create_file(os.path.join(APP_NAME, "views.py"), """
from django.shortcuts import render, redirect
from .forms import AnketForm
from .models import Ogrenci
import random

def kulup_hesapla(tekno_p, el_p, dil_p, strat_p, sanat_p):
    puanlar = {
        'teknoloji': tekno_p,
        'el_becerisi': el_p,
        'dil': dil_p,
        'strateji': strat_p,
        'sanat': sanat_p
    }

    max_puan = max(puanlar.values())
    kazananlar = [k for k, v in puanlar.items() if v == max_puan]
    secilen_kategori = random.choice(kazananlar)

    if secilen_kategori == 'teknoloji':
        return random.choice(['Yapay Zeka Kulübü', 'Robotik ve Mekatronik'])
    elif secilen_kategori == 'el_becerisi':
        return random.choice(['Gemi Bağları', 'Gemi Maket Modelciliği', 'El Sanatları'])
    elif secilen_kategori == 'dil':
        return 'Yabancı Dil'
    elif secilen_kategori == 'strateji':
        return 'Satranç'
    else:
        return random.choice(['Müzik', 'Fotoğrafçılık'])

def anket_view(request):
    if request.method == 'POST':
        form = AnketForm(request.POST, request.FILES)
        if form.is_valid():
            ogrenci = form.save(commit=False)

            p_tekno = ogrenci.tekno_s1 + ogrenci.tekno_s2
            p_el = ogrenci.el_s1 + ogrenci.el_s2
            p_dil = ogrenci.dil_s1 + ogrenci.dil_s2
            p_strat = ogrenci.strat_s1 + ogrenci.strat_s2
            p_sanat = ogrenci.sanat_s1 + ogrenci.sanat_s2

            kulup = kulup_hesapla(p_tekno, p_el, p_dil, p_strat, p_sanat)

            ogrenci.tahmin_edilen_kulup = kulup
            ogrenci.save()
            return render(request, 'anket/sonuc.html', {'ogrenci': ogrenci, 'kulup': kulup})
    else:
        form = AnketForm()
    return render(request, 'anket/form.html', {'form': form})

def liste_view(request):
    ogrenciler = Ogrenci.objects.all().order_by('-kayit_tarihi')
    return render(request, 'anket/liste.html', {'ogrenciler': ogrenciler})
""")

    # URLS.PY (Uygulama)
    create_file(os.path.join(APP_NAME, "urls.py"), """
from django.urls import path
from . import views

urlpatterns = [
    path('', views.anket_view, name='anket'),
    path('liste/', views.liste_view, name='liste'),
]
""")

    # --- 6. HTML TEMPLATES ---

    # BASE.HTML
    create_file(os.path.join(APP_NAME, "templates", APP_NAME, "base.html"), """
<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Okul Kulüp Sistemi</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { background-color: #f8f9fa; }
        .card { margin-top: 20px; border: none; shadow: 0 4px 6px rgba(0,0,0,0.1); }
        .header { background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%); color: white; padding: 30px 0; margin-bottom: 30px; }
        .section-title { border-bottom: 2px solid #eee; padding-bottom: 10px; margin-bottom: 20px; color: #444; }
    </style>
</head>
<body>
    <div class="header text-center">
        <h1>🎓 Öğrenci Kulüp Yönlendirme Sistemi</h1>
    </div>
    <div class="container pb-5">
        {% block content %}{% endblock %}
    </div>
</body>
</html>
""")

    # FORM.HTML
    create_file(os.path.join(APP_NAME, "templates", APP_NAME, "form.html"), """
{% extends 'anket/base.html' %}

{% block content %}
<div class="row justify-content-center">
    <div class="col-lg-8">
        <div class="card p-4">
            <h3 class="mb-2 text-center">Hazırbulunuşluk ve İlgi Anketi</h3>
            <p class="text-muted text-center mb-4">Lütfen 1 (En Az) - 5 (En Çok) arası puanlayın.</p>

            <form method="post" enctype="multipart/form-data">
                {% csrf_token %}

                <div class="row mb-4 p-3 bg-light rounded">
                    <h5 class="section-title">Öğrenci Bilgileri</h5>
                    <div class="col-md-4">{{ form.ogrenci_no.label_tag }} {{ form.ogrenci_no }}</div>
                    <div class="col-md-4">{{ form.isim.label_tag }} {{ form.isim }}</div>
                    <div class="col-md-4">{{ form.soyisim.label_tag }} {{ form.soyisim }}</div>
                </div>

                <h5 class="section-title">🤖 Teknoloji ve Bilim</h5>
                <div class="mb-3">
                    <label class="form-label">1. Bilgisayar programları, kodlama ve algoritmalar ne kadar ilgini çekiyor?</label>
                    {{ form.tekno_s1 }}
                </div>
                <div class="mb-3">
                    <label class="form-label">2. Robotların nasıl hareket ettiğini veya elektronik devreleri merak ediyor musun?</label>
                    {{ form.tekno_s2 }}
                </div>

                <h5 class="section-title mt-4">🎨 El Becerisi ve Tasarım</h5>
                <div class="mb-3">
                    <label class="form-label">3. Gemi maketleri, ahşap boyama veya detaylı el işçiliği yapmak ister misin?</label>
                    {{ form.el_s1 }}
                </div>
                <div class="mb-3">
                    <label class="form-label">4. Denizcilik düğümleri atmak veya üç boyutlu nesneler tasarlamak ilgini çeker mi?</label>
                    {{ form.el_s2 }}
                </div>

                <h5 class="section-title mt-4">🌍 Dil ve Kültür</h5>
                <div class="mb-3">
                    <label class="form-label">5. Yeni bir yabancı dil (İngilizce, İspanyolca vb.) öğrenme isteğin nedir?</label>
                    {{ form.dil_s1 }}
                </div>
                <div class="mb-3">
                    <label class="form-label">6. Yabancı kültürleri tanımak, farklı dillerde dizi/film izlemek hoşuna gider mi?</label>
                    {{ form.dil_s2 }}
                </div>

                <h5 class="section-title mt-4">♟️ Strateji ve Zeka</h5>
                <div class="mb-3">
                    <label class="form-label">7. Satranç gibi hamle hesabı gerektiren oyunları sever misin?</label>
                    {{ form.strat_s1 }}
                </div>
                <div class="mb-3">
                    <label class="form-label">8. Karmaşık problemleri çözmek ve analitik düşünmek seni heyecanlandırır mı?</label>
                    {{ form.strat_s2 }}
                </div>

                <h5 class="section-title mt-4">🎵 Sanat ve İfade</h5>
                <div class="mb-3">
                    <label class="form-label">9. Bir enstrüman çalmak veya koroda şarkı söylemek ister misin?</label>
                    {{ form.sanat_s1 }}
                </div>
                <div class="mb-3">
                    <label class="form-label">10. Fotoğraf çekmek, kadraj ayarlamak veya görsel sanatlarla uğraşmak?</label>
                    {{ form.sanat_s2 }}
                </div>

                <h5 class="section-title mt-4">🏆 Başarı Belgesi (Opsiyonel)</h5>
                <div class="mb-3">
                    <label class="form-label">Varsa ilgili olduğun alanla ilgili sertifika veya madalya fotoğrafı yükle:</label>
                    {{ form.sertifika }}
                </div>

                <button type="submit" class="btn btn-primary w-100 btn-lg mt-3">Sonucumu Göster</button>
            </form>

            <div class="text-center mt-3">
                <a href="{% url 'liste' %}">Tüm Listeyi Gör</a>
            </div>
        </div>
    </div>
</div>
{% endblock %}
""")

    # SONUC.HTML
    create_file(os.path.join(APP_NAME, "templates", APP_NAME, "sonuc.html"), """
{% extends 'anket/base.html' %}

{% block content %}
<div class="row justify-content-center">
    <div class="col-md-8 text-center">
        <div class="card p-5 border-success">
            <h2 class="display-5 text-success">Harika! {{ ogrenci.isim }}</h2>
            <p class="lead">Verdiğin cevaplar ve yeteneklerine göre seni şu kulübe öneriyoruz:</p>
            <hr>
            <h1 class="fw-bold text-primary display-3">{{ kulup }}</h1>

            {% if ogrenci.sertifika %}
            <div class="alert alert-info mt-4">
                <strong>Belge Yüklendi:</strong> <a href="{{ ogrenci.sertifika.url }}" target="_blank">Görüntüle</a>
            </div>
            {% endif %}

            <div class="mt-4">
                <a href="{% url 'anket' %}" class="btn btn-outline-dark">Yeni Form</a>
                <a href="{% url 'liste' %}" class="btn btn-outline-primary">Listeye Git</a>
            </div>
        </div>
    </div>
</div>
{% endblock %}
""")

    # LISTE.HTML
    create_file(os.path.join(APP_NAME, "templates", APP_NAME, "liste.html"), """
{% extends 'anket/base.html' %}

{% block content %}
<div class="card p-4">
    <div class="d-flex justify-content-between align-items-center mb-4">
        <h3>📋 Kayıtlı Öğrenciler</h3>
        <a href="{% url 'anket' %}" class="btn btn-primary">+ Yeni Öğrenci</a>
    </div>

    <div class="table-responsive">
        <table class="table table-striped table-hover align-middle">
            <thead class="table-dark">
                <tr>
                    <th>No</th>
                    <th>Ad Soyad</th>
                    <th>Önerilen Kulüp</th>
                    <th>Tekno P.</th>
                    <th>El P.</th>
                    <th>Sanat P.</th>
                    <th>Belge</th>
                </tr>
            </thead>
            <tbody>
                {% for ogr in ogrenciler %}
                <tr>
                    <td>{{ ogr.ogrenci_no }}</td>
                    <td>{{ ogr.isim }} {{ ogr.soyisim }}</td>
                    <td><span class="badge bg-primary fs-6">{{ ogr.tahmin_edilen_kulup }}</span></td>
                    <td>{{ ogr.tekno_s1|add:ogr.tekno_s2 }}</td>
                    <td>{{ ogr.el_s1|add:ogr.el_s2 }}</td>
                    <td>{{ ogr.sanat_s1|add:ogr.sanat_s2 }}</td>
                    <td>
                        {% if ogr.sertifika %}
                            <a href="{{ ogr.sertifika.url }}" target="_blank" class="btn btn-sm btn-info text-white">İndir</a>
                        {% else %}
                            <span class="text-muted">-</span>
                        {% endif %}
                    </td>
                </tr>
                {% empty %}
                <tr>
                    <td colspan="7" class="text-center py-3">Henüz kayıt bulunmamaktadır.</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</div>
{% endblock %}
""")

    print("\n" + "=" * 60)
    print("DJANGO PROJESİ BAŞARIYLA HAZIRLANDI!")
    print("=" * 60)
    print(f"1. Klasöre girin: cd {PROJECT_NAME}")
    print("2. Varsa eski veritabanını silin (db.sqlite3).")
    print("3. Veritabanını oluşturun:")
    print("   python manage.py makemigrations")
    print("   python manage.py migrate")
    print("4. Sunucuyu başlatın:")
    print("   python manage.py runserver")


if __name__ == "__main__":
    create_structure()