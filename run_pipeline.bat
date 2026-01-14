@echo off
SETLOCAL ENABLEDELAYEDEXPANSION

echo === Step 1: Generate synthetic data ===
python scripts\generate_synthetic.py
IF ERRORLEVEL 1 (
    echo Error in generate_synthetic.py
    EXIT /B 1
)

echo === Step 2: Use synthetic_data as AllData ===
copy /Y data\synthetic_data.csv data\AllData.csv

REM Если хочешь подключить TgStat обогащение — раскомментируй:
REM echo === Step 3: Collect channel features from TgStat ===
REM python scripts\collect_tgstat.py
REM IF ERRORLEVEL 1 (
REM     echo Error in collect_tgstat.py
REM     EXIT /B 1
REM )

echo === Step 3: Train model ===
python scripts\train_model.py
IF ERRORLEVEL 1 (
    echo Error in train_model.py
    EXIT /B 1
)

echo === Step 4: Start FastAPI server ===
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
