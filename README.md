# Sales Data Quality

Kiçik Python layihəsi: 5 000 sintetik satış qeydi yaradır, təmizləyir, təhlil edir və PostgreSQL-ə yükləyir.

## Başlamaq

```powershell
python -m pip install -e ".[dev]"
python scripts/generate_dataset.py
```

`data/sales.csv` faylı tarix, region, məhsul, say, vahid qiymət və hesablanmış gəlir sütunlarını saxlayır. Dataset nümunə məqsədlidir; real müştəri məlumatı deyil.

## PostgreSQL

```powershell
docker compose up -d postgres
$env:DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/sales"
python scripts/load_database.py
```

Sxem və regionlar üzrə gəlir sorğusu `sql/` qovluğundadır. Məlumat yükləmə eyni `record_id` üçün təhlükəsiz təkrar icraya imkan verir.

## Yoxlama

```powershell
pytest -v
ruff check .
```

GitHub Actions hər `push` və `pull_request` hadisəsində lint, pytest və PostgreSQL inteqrasiya testini işlədir.

## Texniki hesabat

- 5 000 sətir sabit seed-li NumPy generatoru ilə yaradılır.
- Pandas emalı gəliri hesablayır; keyfiyyət yoxlamaları boş dəyərləri, təkrarlanan ID-ləri və etibarsız sayları yoxlayır.
- NumPy/Pandas statistikası ümumi, orta və median gəliri, həmçinin standart kənarlaşmanı verir.
- PostgreSQL məhdudiyyətləri əsas məlumat keyfiyyətini bazada da qoruyur.
- Testlər generasiya, emal, keyfiyyət, statistika və PostgreSQL sorğusunu əhatə edir.
- Lokal testlərdə PostgreSQL URL verilməzsə, yalnız inteqrasiya testi buraxılır; CI-də PostgreSQL xidməti işə salınır.
