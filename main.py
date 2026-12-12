from pypdf import PdfReader
from gtts import gTTS
import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
root = tk.Tk()
root.withdraw()

pdf_path = filedialog.askopenfilename(
    title="Select a PDF file",
    filetypes=[("PDF files", "*.pdf")]
)

root.destroy()

if not pdf_path:
    print("No PDF selected.")
    raise SystemExit

pdf = PdfReader(pdf_path)

text = ""

for page in pdf.pages:
    text += page.extract_text()

print(text)
print("Total characters:", len(text))
tts = gTTS(text=text, lang="en")
from pathlib import Path

output_name = filedialog.asksaveasfilename(
    title="Save Audiobook",
    defaultextension=".mp3",
    initialfile=Path(pdf_path).stem + "_audiobook.mp3",
    filetypes=[("MP3 files", "*.mp3")]
)

if not output_name:
    print("Save cancelled.")
    raise SystemExit
messagebox.showinfo(
    "Success",
    f"Audiobook saved as {output_name}"
)
