
---

## Скрипты запуска конвейера

Ниже два варианта: для Linux/macOS (`.sh`) и для Windows (`.bat`). Они идут по шагам:

1. Генерация synthetic data  
2. Обучение модели  
3. Запуск API

Если хочешь, можешь добавить туда и `collect_tgstat.py`.

---

### 1) `run_pipeline.sh` (Linux/macOS)

```bash
#!/usr/bin/env bash

set -e

echo "=== Step 1: Generate synthetic data ==="
python scripts/generate_synthetic.py

echo "=== Step 2: Use synthetic_data as AllData ==="
cp data/synthetic_data.csv data/AllData.csv

# Если хочешь подключить TgStat обогащение — раскомментируй:
# echo "=== Step 3: Collect channel features from TgStat ==="
# python scripts/collect_tgstat.py

echo "=== Step 3: Train model ==="
python scripts/train_model.py

echo "=== Step 4: Start FastAPI server ==="
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
