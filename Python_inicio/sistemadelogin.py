import customtkinter as ctk
import sqlite3 as sqlite

app = ctk.CTk()
app.geometry("1200x800")
conn = sqlite.connect('newdb.db')
cursor = conn.cursor()

def criar_tabela():
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            senha TEXT NOT NULL
        )
    ''')
    conn.commit()
    
def criar_usuario():
    nome = entry_nome.get()
    email = entry_email.get()
    senha = entry_senha.get()

    cursor.execute("INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)", (nome, email, senha))
    conn.commit()
    label_status.configure(text="Usuário criado com sucesso!")

def criar_entrys():
    global entry_nome, entry_email, entry_senha
    label_nome = ctk.CTkLabel(app, text="Nome:")
    label_nome.pack(pady=10)
    entry_nome = ctk.CTkEntry(app)
    entry_nome.pack(pady=10)

    label_email = ctk.CTkLabel(app, text="Email:")
    label_email.pack(pady=10)
    entry_email = ctk.CTkEntry(app)
    entry_email.pack(pady=10)

    label_senha = ctk.CTkLabel(app, text="Senha:")
    label_senha.pack(pady=10)
    entry_senha = ctk.CTkEntry(app, show="*")
    entry_senha.pack(pady=10)

    botao_criar = ctk.CTkButton(app, text="Criar Usuário", command=criar_usuario)
    botao_criar.pack(pady=20)

    global label_status
    label_status = ctk.CTkLabel(app, text="")
    label_status.pack(pady=10)


def login_usuario():
    email = entry_email.get()
    senha = entry_senha.get()

    cursor.execute("SELECT * FROM usuarios WHERE email = ? AND senha = ?", (email, senha))
    usuario = cursor.fetchone()

    if usuario:
        label_status.configure(text=f"Bem-vindo, {usuario[1]}!")
    else:
        label_status.configure(text="Email ou senha incorretos.")

criar_tabela()

criar_entrys()


app.mainloop()