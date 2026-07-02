# Gemini MarkItDown OCR Converter

Questo progetto integra la libreria **Microsoft MarkItDown** con i modelli **Google Gemini** (usando l'endpoint compatibile con OpenAI) per consentire la conversione automatica di PDF scansionati, immagini e documenti Office in formato Markdown tramite OCR.

Il progetto include sia uno script da terminale, sia uno script con interfaccia grafica (GUI), oltre a un comodo automatismo per Windows (Drag & Drop) tramite file Batch.

---

## 🛠️ Requisiti e Installazione

Assicurati di avere [Python 3.x](https://www.python.org/) installato e aggiunto alle variabili d'ambiente del tuo sistema.

1. Clona questo repository (o scarica i file in una cartella).
2. Apri il terminale nella cartella del progetto e installa le dipendenze:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🔑 Configurazione Chiave API

Per far funzionare l'OCR con Gemini:
1. Ottieni una chiave API gratuita da [Google AI Studio](https://aistudio.google.com/).
2. Crea un file nominato `.env` nella cartella principale del progetto.
3. Inserisci all'interno del file `.env` la tua chiave nel seguente formato:
   ```env
   GEMINI_API_KEY=la-tua-chiave-api-qui
   ```

*(Nota: Il file `.env` è già inserito nel `.gitignore` per evitare che la tua chiave privata venga pubblicata accidentalmente su GitHub).*

---

## 🚀 Come Usare lo Strumento

Hai tre modi comodi per avviare la conversione:

### Metodo 1: Drag & Drop (Windows - Consigliato)
Prendi un file (un PDF scansionato o un'immagine) e **trascinalo direttamente sull'icona del file `run_ocr.bat`** in Esplora Risorse. 
Lo script si occuperà di fare tutto in automatico e lascerà aperta la finestra alla fine per mostrarti il risultato.

### Metodo 2: Doppio Click su `run_ocr.bat`
1. Fai doppio click su `run_ocr.bat`.
2. Si aprirà una finestra nera che ti chiederà di trascinare il file all'interno.
3. Trascina il file PDF/immagine nella finestra e premi **INVIO**.

### Metodo 3: Interfaccia Grafica (GUI)
Se preferisci usare una finestra con i pulsanti, apri il terminale ed esegui:
```bash
python gui_ocr.py
```
Si aprirà una comoda finestra desktop in cui potrai selezionare il file con un click e vedere i risultati dell'OCR in tempo reale.

---

## 📂 Struttura del Progetto

* `run_ocr.bat`: Script batch per avviare rapidamente lo strumento su Windows.
* `ocr_converter.py`: Script core per la conversione da riga di comando.
* `gui_ocr.py`: Interfaccia grafica Tkinter per una selezione facilitata dei file.
* `requirements.txt`: Elenco delle librerie Python richieste.
* `.gitignore`: Configurazione per escludere file temporanei e chiavi API dal controllo di versione.
