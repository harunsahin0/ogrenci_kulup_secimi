import os

PROJECT_NAME = "okul_kulupleri"
APP_NAME = "anket"


def create_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print(f"✅ Oluşturuldu: {path}")


def prepare_for_railway():
    print("🚂 Railway Dağıtım Hazırlığı Başlıyor...\n")

    # 1. REQUIREMENTS.TXT (Sunucunun kurması gereken paketler)
    req_content = """
django>=5.0
gunicorn
whitenoise
dj-database-url
psycopg2-binary
    """
    create_file("requirements.txt", req_content)

    # 2. PROCFILE (Railway'in uygulamayı nasıl başlatacağı)
    # Not: wsgi dosyasının proje klasörü içinde olduğunu varsayıyoruz.
    create_file("Procfile", f"web: gunicorn {PROJECT_NAME}.wsgi")

    # 3. RUNTIME.TXT (Python sürümü)
    create_file("runtime.txt", "python-3.12.2")

    # 4. .GITIGNORE (Gereksiz dosyaların GitHub'a gitmesini engeller)
    ignore_content = """
*.pyc
__pycache__
db.sqlite3
/media
.env
.DS_Store
/venv
    """
    create_file(".gitignore", ignore_content)

    # 5. SETTINGS.PY GÜNCELLEME (Production Ayarları)
    # settings.py dosyasını Railway uyumlu hale getiriyoruz.
    settings_path = os.path.join(PROJECT_NAME, "settings.py")

    settings_content = f"""
import os
from pathlib import Path
import dj_database_url

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.environ.get('SECRET_KEY', 'django-insecure-default-key')

# Railway'de DEBUG False olmalı, ama geliştirme sırasında sorun çıkarsa True yapabilirsin.
DEBUG = True 

# Railway domainini otomatik kabul etmesi için '*'
ALLOWED_HOSTS = ['*']

# Form güvenliği için (Railway domaini HTTPS kullanır)
CSRF_TRUSTED_ORIGINS = ['https://*.railway.app']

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
    'whitenoise.middleware.WhiteNoiseMiddleware',  # WhiteNoise eklendi (CSS için şart)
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

# VERİTABANI AYARI (Otomatik geçiş yapar)
# Eğer Railway'deyse PostgreSQL kullanır, bilgisayarındaysa SQLite.
DATABASES = {{
    'default': dj_database_url.config(
        default='sqlite:///' + str(BASE_DIR / 'db.sqlite3'),
        conn_max_age=600
    )
}}

LANGUAGE_CODE = 'tr-tr'
TIME_ZONE = 'Europe/Istanbul'
USE_I18N = True
USE_TZ = True

# Statik Dosyalar (CSS/JS) - WhiteNoise Ayarları
STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Medya Dosyaları (Geçici depolama uyarısı ile)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
    """
    create_file(settings_path, settings_content)

    print("\n" + "=" * 50)
    print("🚀 PROJE RAILWAY İÇİN HAZIRLANDI!")
    print("=" * 50)
    print("Şimdi sırasıyla şu adımları yap:")
    print("1. Terminali aç ve projeyi GitHub'a yükle:")
    print("   git init")
    print("   git add .")
    print("   git commit -m 'Railway deployment hazirligi'")
    print("   git branch -M main")
    print("   git remote add origin <SENIN_GITHUB_REPO_LINKIN>")
    print("   git push -u origin main")
    print("\n2. Sonra Railway.app'e gidip projeyi oluştur.")


if __name__ == "__main__":
    # Önce ana klasöre (okul_kulupleri) girdiğinden emin oluyoruz
    if os.path.exists(PROJECT_NAME):
        os.chdir(PROJECT_NAME)
        prepare_for_railway()
    else:
        print(
            f"HATA: '{PROJECT_NAME}' klasörü bulunamadı. Lütfen 'kurulum.py' dosyasını çalıştırdığınız yerde olduğunuzdan emin olun.")