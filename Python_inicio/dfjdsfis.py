import sqlite3

conexao = sqlite3.connect("db01.db")
cursor = conexao.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS bolsonaro20224 (
               id INTEGER NOT NULL PRIMARY KEY ,
               titular TEXT NOT NULL,
               saldo FLOAT NOT NULL,
               cpf TEXT NOT NULL UNIQUE 
               )""")
cursor.execute("""INSERT INTO bolsonaro20224
               (titular, saldo, cpf) VALUES
               ('bolsonaro', 222, '29842')""")
conexao.commit()