import customtkinter as ctk

def checar_login():
    usuario = entrada_usuario.get()
    senha = entrada_senha.get()

    if usuario == "admin" and senha == "1234":
        label_resultado.configure(text="Login bem-sucedido!", text_color="green")
    else:
        label_resultado.configure(text="Usuário ou senha incorretos.", text_color="red")
        

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.geometry("400x300")
app.title("Teste 1 ")

label_usuario = ctk.CTkLabel(app, text="Usuário:")
label_usuario.pack(pady=10)
entrada_usuario = ctk.CTkEntry(app, placeholder_text="Digite seu usuário:")
entrada_usuario.pack(pady=10)

label_senha = ctk.CTkLabel(app, text= "Senha:")
label_senha.pack(pady=10)
entrada_senha = ctk.CTkEntry(app, placeholder_text="Digite sua senha", show="*")
entrada_senha.pack(pady=10)

senha_botao = ctk.CTkButton(app, text="Login", command=checar_login)
senha_botao.pack(pady=10)

label_resultado = ctk.CTkLabel(app, text="")
label_resultado.pack(pady=10)

app.mainloop()