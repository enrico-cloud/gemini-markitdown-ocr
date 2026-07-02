@echo off
cd /d "%~dp0"

rem Legge il file passato come argomento (se trascinato sopra il .bat)
set "TARGET_FILE=%~1"

rem Se non è stato trascinato nulla, chiede all'utente di trascinare il file dentro la finestra
if not defined TARGET_FILE (
    echo ============================================================
    echo           STRUMENTO DI CONVERSIONE OCR (GEMINI)
    echo ============================================================
    echo.
    echo TRASCINA il file PDF o l'Immagine qui dentro e premi INVIO:
    echo.
    set /p "TARGET_FILE="
)

rem Rimuove le virgolette in modo sicuro (senza causare errori di sintassi nel batch)
if defined TARGET_FILE (
    set "TARGET_FILE=%TARGET_FILE:"=%"
)

echo.
echo Elaborazione del file in corso...
python ocr_converter.py "%TARGET_FILE%"
echo.
echo ============================================================
pause
