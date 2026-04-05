import PyPDF2
import pyttsx3
#from pydub import audio_segment
from pathlib import Path
import os
import subprocess
import customtkinter as ctk
import tkinter as tk

#caminho_espeak = r"C:\Program Files (x86)\eSpeak\command_line\espeak.exe"
#subprocess.run([caminho_espeak, '-v', 'pt+f1', 'Olá, Ageu!'])

engine = pyttsx3.init()
voices = engine.getProperty('voices')


opcoes = ["pt", "en"]

def selecionar_arquivo():
    global caminho_arquivo
    caminho_arquivo = ctk.filedialog.askopenfilename()


def executar():
    numero_lingua = lingua()
    conteudo = ler_pdf(caminho_arquivo)
    falar_conteudo_do_pdf(numero_lingua, conteudo)


def lingua(): 
    lingua_escolhida = lista.get()
    if lingua_escolhida == 'português':
        return 0
    elif lingua_escolhida == 'inglês':
        return 1
    else:
        return 0


def ler_pdf(caminho_pdf):
    with open(caminho_pdf, 'rb') as pdf_lido:
        reader = PyPDF2.PdfReader(pdf_lido)
        global conteudo
        conteudo = ""
        for pagina in reader.pages:
            conteudo += pagina.extract_text()
    return conteudo
    
def falar_conteudo_do_pdf(numero_lingua, conteudo):
    engine.setProperty('voice', voices[numero_lingua].id)
    engine.setProperty('rate', 200)
    engine.setProperty('volume', 0.7)
    engine.say(conteudo)
    engine.runAndWait()
    engine.save_to_file(conteudo, "pdf_em_audio.mp3")

for i, voice in enumerate(voices):
    print(f"{i}: {voice.name} - {voice.id}")



app = ctk.CTk()
app.geometry("400x300")
app.title("Teste final ")
ctk.set_appearance_mode("dark")

label_funcao = ctk.CTkLabel(app, text="PDF para Audio")
label_funcao.pack(pady=10)

lista = ctk.CTkComboBox(
    master=app,
    values=["português", "inglês"],
)
lista.pack(pady=10)

botao = ctk.CTkButton(app, text="Converter PDF", command=executar)
botao.pack(pady=10)

botao_arquivo = ctk.CTkButton(app, text="Selecionar arquivo", command=selecionar_arquivo)
botao_arquivo.pack(pady=10)



app.mainloop()
