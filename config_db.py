#   Negócios sistêmicos do BD

import sqlite3 as Sql
from sqlite3 import Connection
from typing import TextIO
from constants.paths import DB_NOME, SEED_NOME, SQUEMA_NOME


def get_conexao():
    #    Conecta ao SQL e coleta a Row/Dados
    #  em formato Dict de fábrica de antemão 
    conn = Sql.connect(DB_NOME)
    conn.row_factory = Sql.Row

    return conn

def iniciar():
    try:
        criar_atualizar_db()
        semear_tabelas()

    except ConnectionError as e:
        return print("Erro: ", str(e))


def criar_atualizar_db():
    try:
        with get_conexao() as conn:

            with open(SQUEMA_NOME, "r", encoding="utf-8") as f:
                #   Declara tipos (para aparecerem comandos kk) executa leitura única do squema
                conn: Connection  
                f: TextIO        
                
                conn.executescript(f.read())

            conn.commit()
            print("\nDB criado e atualizado!")

    except ConnectionError as e:
        pass    #   implementar print de erro no View Model 


def semear_tabelas():
    try:
        with get_conexao() as conn:
            conn: Connection

            # #   Inserindo teste (por na classe de testes dps)
            # q1 = """
            # INSERT INTO Conversa (id, data_hora, nome)
            # VALUES (?, ?, ?)
            # """

            # q2 = """
            # INSERT INTO Resposta (id, id_conversa, data_hora)
            # VALUES (?, ?, ?)
            # """

            with open(SEED_NOME, "r", encoding="utf-8") as f:
                f:  TextIO
                conn.executescript(f.read())

            conn.commit()
            print("\nTabelas semeadas!")

    except ConnectionError as E:
        pass
                   

#iniciar()