import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox
from markitdown import MarkItDown
from openai import OpenAI

def convert_file(file_path, text_widget, status_label):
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
        messagebox.showerror("Errore", "Chiave API Gemini non trovata in .env o nelle variabili d'ambiente.")
        return

    status_label.config(text="Conversione in corso con OCR... Attendere prego.", fg="blue")
    text_widget.delete("1.0", tk.END)
    # Forza l'aggiornamento dell'interfaccia grafica
    status_label.update_idletasks()

    try:
        gemini_client = OpenAI(
            api_key=api_key,
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
        )
        md = MarkItDown(enable_plugins=True, llm_client=gemini_client, llm_model="gemini-2.5-flash")
        result = md.convert(file_path)
        
        text_widget.insert(tk.END, result.text_content)
        
        output_path = os.path.splitext(file_path)[0] + ".md"
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(result.text_content)
            
        status_label.config(text=f"Completato! Salvato in: {os.path.basename(output_path)}", fg="green")
        messagebox.showinfo("Successo", f"File convertito con successo!\nSalvato in: {output_path}")
    except Exception as e:
        status_label.config(text="Errore durante la conversione.", fg="red")
        messagebox.showerror("Errore", f"Si è verificato un errore:\n{str(e)}")

def select_file(text_widget, status_label):
    file_path = filedialog.askopenfilename(
        title="Seleziona file da convertire",
        filetypes=[
            ("Tutti i file supportati", "*.pdf;*.docx;*.pptx;*.xlsx;*.png;*.jpg;*.jpeg"),
            ("PDF", "*.pdf"),
            ("Immagini", "*.png;*.jpg;*.jpeg"),
            ("Office (Word/PowerPoint/Excel)", "*.docx;*.pptx;*.xlsx")
        ]
    )
    if file_path:
        convert_file(file_path, text_widget, status_label)

# Creazione interfaccia grafica
root = tk.Tk()
root.title("Gemini MarkItDown OCR")
root.geometry("700x550")

# Stile minimale
root.configure(bg="#f5f5f5")

title_label = tk.Label(root, text="MarkItDown OCR con Gemini", font=("Arial", 16, "bold"), bg="#f5f5f5", fg="#333")
title_label.pack(pady=15)

btn = tk.Button(
    root, 
    text="Seleziona File e Converti", 
    command=lambda: select_file(text, status), 
    bg="#1a73e8", 
    fg="white", 
    font=("Arial", 11, "bold"), 
    padx=15, 
    pady=8,
    relief=tk.FLAT
)
btn.pack(pady=10)

status = tk.Label(root, text="Seleziona un file per iniziare", font=("Arial", 10, "italic"), bg="#f5f5f5", fg="#666")
status.pack(pady=5)

# Casella di testo per mostrare il markdown generato
text = tk.Text(root, wrap=tk.WORD, font=("Consolas", 10), bg="white", fg="#333", relief=tk.SUNKEN, bd=1)
text.pack(pady=15, padx=20, fill=tk.BOTH, expand=True)

root.mainloop()
