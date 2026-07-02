import os
import sys
from markitdown import MarkItDown
from openai import OpenAI

def main():
    # Carica la chiave da ambiente o da file .env locale
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key and os.path.exists(".env"):
        try:
            with open(".env", "r", encoding="utf-8") as f:
                for line in f:
                    if line.strip().startswith("GEMINI_API_KEY="):
                        api_key = line.split("=", 1)[1].strip()
                        break
        except Exception:
            pass

    if not api_key:
        print("Errore: La chiave API non è impostata in GEMINI_API_KEY nè nel file .env.")
        print("Impostala con il comando:")
        print("  $env:GEMINI_API_KEY=\"la-tua-chiave-api\"   (in PowerShell)")
        print("  set GEMINI_API_KEY=la-tua-chiave-api       (in CMD)")
        sys.exit(1)

    # Controlla gli argomenti passati
    if len(sys.argv) < 2:
        print("Uso: python ocr_converter.py <percorso_del_documento>")
        sys.exit(1)

    file_path = sys.argv[1]
    if not os.path.exists(file_path):
        print(f"Errore: Il file '{file_path}' non esiste.")
        sys.exit(1)

    print(f"Inizializzazione del client OpenAI-compatibile per Gemini...")
    # Configura il client per usare Gemini tramite l'endpoint compatibile con OpenAI
    gemini_client = OpenAI(
        api_key=api_key,
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
    )

    print("Inizializzazione di MarkItDown con plugin OCR abilitati...")
    # Crea l'istanza di MarkItDown abilitando i plugin e impostando Gemini come client LLM
    md = MarkItDown(
        enable_plugins=True,
        llm_client=gemini_client,
        llm_model="gemini-2.5-flash"  # Usa gemini-2.5-flash per estrazione visiva veloce
    )

    print(f"Conversione del file '{file_path}' in corso (inclusa OCR)...")
    try:
        result = md.convert(file_path)
        print("\n--- CONTENUTO ESTRATTO IN MARKDOWN ---")
        print(result.text_content)
        print("--------------------------------------")
        
        # Salva facoltativamente il risultato in un file .md
        output_path = os.path.splitext(file_path)[0] + ".md"
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(result.text_content)
        print(f"\nConversione completata! Risultato salvato in: {output_path}")

    except Exception as e:
        print(f"Errore durante la conversione: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
