import PyPDF2
import pyttsx3
import customtkinter as ctk
#from pydub import audio_segment
from pathlib import Path
import os
import subprocess
from tkinter import filedialog
import sqlite3 as sql

conexao = sql.connect("db02.db")
cursor = conexao.cursor()

def criar_tabela():
    cursor.execute("""CREATE IF NOT EXISTS login1 (
                   id INTEGER PRIMARY KEY AUTOINCREMENT.
                   nome TEXT NOT NULL
                   email TEXT NOT NULL UNIQUE
                   senha TEXT NOT NULL
                   )"""
                )
    cursor.commit()
    
caminho_espeak = r"C:\Program Files (x86)\eSpeak\command_line\espeak.exe"
subprocess.run([caminho_espeak, '-v', 'pt+f1', 'Olá, Ageu!'])

engine = pyttsx3.init()
voices = engine.getProperty('voices')
#caminho_pdf = Path(input("Qual o caminho do pdf? :").strip('""'))

lingua = input("Qual a lingua? (pt,en): ").strip().lower()
if lingua == 'pt':
    numero_lingua = 0
elif lingua == 'en':
    numero_lingua = 1
    



def ler_pdf():
    arquivo = pegar_arquivo()
    pdf_lido =open(arquivo, 'rb')
    reader = PyPDF2.PdfReader(pdf_lido)
    conteudo = ""
    for page in reader.pages:
        conteudo += page.extract_text() + "/n"
    return conteudo

def falar_conteudo_do_pdf():
    conteudo = ler_pdf()
    engine.setProperty('voice', voices[numero_lingua].id)
    engine.setProperty('rate', 200)
    engine.setProperty('volume', 0.7)
    engine.say(conteudo)
    engine.runAndWait()
    #engine.save_to_file(conteudo, "pdf_em_audio.mp3")

def pegar_arquivo():
    arquivo = filedialog.askopenfilename(
    title="Selecione um PDF",
    filetypes=[("PDF", "*.pdf")]
)

      
    return arquivo

def gui():
    print()

ctk.set_default_color_theme("blue")
ctk.set_appearance_mode("dark")
app = ctk.CTk()
app.geometry("400x300")
app.title("Leitor de PDF")

for i, voice in enumerate(voices):
    print(f"{i}: {voice.name} - {voice.id}")

botao = ctk.CTkButton(app, text="Escolher Arquivo", command=pegar_arquivo) 
botao.pack(pady=20)
botao2 = ctk.CTkButton(app, text="Começar", command=falar_conteudo_do_pdf)
botao2.pack(pady=20)

app.mainloop()