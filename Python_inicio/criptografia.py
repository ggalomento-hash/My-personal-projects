
from cryptography.fernet import Fernet

key = Fernet.generate_key()
f = Fernet(key)

def criptografar(texto):

    criptografado = f.encrypt(texto.encode())

    return criptografado


mensagem = input("Que mensagem você deseja encriptar? :")
embaralhado = criptografar(mensagem)


print("Aqui está a mensagem encriptada:",embaralhado)

def descriptografar():
    descriptografado = f.decrypt(embaralhado)
    return descriptografado.decode()

ordenado = descriptografar()

print("Escolha uma das opções:")
print("1- Descriptografar")
print("2- Deixar encriptado")
resposta = input("Digite sua resposta:  ")

if resposta == "1":
    print(ordenado)
else:
    1+1










