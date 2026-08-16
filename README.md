# Görev API

Basit bir görev yönetim API'si. Kullanıcı kaydı olabilir, JWT ile giriş yapabilir ve giriş yapan kullanıcı kendi görevlerini ekleyip, düzenleyip, silebilir.

## Gereksinimler

- Docker
- Docker Compose

## Kurulum

1. Repoyu klonla:
   ```bash
   git clone https://github.com/Tikky1/API2
   cd <proje-klasoru>/api
   ```

2. `.env.example` dosyasını `.env` olarak kopyala ve içindeki değerleri doldur:
   ```bash
   copy .env.example .env
   ```
   Doldurman gerekenler:
   ```
   DATABASE_URL=postgresql+psycopg://postgres:hardPassword@db:5432/api-db
   POSTGRES_PASSWORD=hardPassword
   APP_NAME=TikkysAPI
   DEBUG=True
   SECRET_KEY=buraya-kendi-gizli-anahtarini-yaz
   ALGORITHM=HS256
   ```
   Not: `POSTGRES_PASSWORD` ve `DATABASE_URL`'deki şifre aynı olmalı. Host adı olarak `localhost` değil, `db` (Compose'daki servis adı) yazılmalı.

3. Servisleri ayağa kaldır:
   ```bash
   docker compose up
   ```

4. Veritabanı migration'larını çalıştır (servisler ayaktayken, başka bir terminalde):
   ```bash
   docker compose exec api alembic upgrade head
   ```

5. API artık çalışıyor: [http://localhost:8000/docs](http://localhost:8000/docs)

## Kullanım

**1. Kayıt ol**
```bash
http POST localhost:8000/register/ user_name="kullanici1" password="sifre123"
```

**2. Giriş yap, token al**
```bash
http --form POST localhost:8000/token/ username="kullanici1" password="sifre123"
```
Dönen `access_token` değerini sonraki isteklerde kullanacaksın.

**3. Görev ekle**
```bash
http POST localhost:8000/tasks/ title="ilk görevim" done:=false priority:=1 "Authorization:Bearer <TOKEN>"
```

**4. Görevleri listele**
```bash
http localhost:8000/tasks/ "Authorization:Bearer <TOKEN>"
```

## Endpoint'ler

| Method | Path | Açıklama | Yetki |
|---|---|---|---|
| POST | `/register/` | Yeni kullanıcı kaydı | - |
| GET | `/register/` | Tüm kullanıcıları listele | - |
| POST | `/token/` | Giriş yap, JWT token al | - |
| GET | `/token/` | Token'dan kullanıcı bilgisi al | Bearer token |
| GET | `/token/me` | Giriş yapan kullanıcıyı göster | Bearer token |
| GET | `/tasks/` | Görevleri listele (filtreleme/arama destekli) | Bearer token |
| GET | `/tasks/{task_id}` | Tek bir görevi getir | Bearer token |
| POST | `/tasks/` | Yeni görev oluştur | Bearer token |
| PATCH | `/tasks/{task_id}` | Görevi güncelle | - |
| DELETE | `/tasks/{task_id}` | Görevi sil | Bearer token |
| GET | `/ping/` | Sağlık kontrolü | - |

## Veritabanına erişim

```bash
docker compose exec db psql -U postgres -d api-db
```

## Migration ekleme (geliştirici notu)

Model değişikliği yaptıktan sonra:
```bash
docker compose exec api alembic revision --autogenerate -m "aciklama"
docker compose exec api alembic upgrade head
```
