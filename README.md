# DRF Pagination va Rate Limiting (Throttling) Yangiliklar API — Omonboyeva Kumushoy Maqsud qizi

> **Al-Xorazmiy Vorislari • 10-sinf (1004-guruh) Choraklik Loyiha**

- **Muallif (O'quvchi):** Omonboyeva Kumushoy Maqsud qizi
- **Yo'nalish:** Advanced Python Back-end va Prompt Engineering (`axvhub.uz/10-sinf-python`)
- **Mavzu:** I-bob · DRF — Pagination va throttling
- **Loyiha turi:** `DYNAMIC`

## Loyiha tavsifi
Katta hajmdagi IT yangiliklar oqimi uchun PageNumberPagination, LimitOffsetPagination, Anon/User Rate Throttling va Docker deploy loyihasi.

## Fayllar tuzilmasi
- `.env.example`
- `.gitignore`
- `Dockerfile`
- `api/__init__.py`
- `api/models.py`
- `api/permissions.py`
- `api/serializers.py`
- `api/urls.py`
- `api/views.py`
- `config/__init__.py`
- `config/settings.py`
- `config/urls.py`
- `docker-compose.yml`
- `manage.py`
- `requirements.txt`
- `static/index.html`
- `tests/test_api.py`

## Ishga tushirish (Lokal)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Docker orqali ishga tushirish
```bash
docker compose up --build
```
