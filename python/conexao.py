import mysql.connector
from mysql.connector import Error

def conectar_banco():
    """Estabelece e retorna a conexão com o banco de dados."""
    try:
        conexao = mysql.connector.connect(
            host='localhost', database='locadora_bd1',
            user='root', password='@IFCe1234'
        )
        if conexao.is_connected():
            return conexao
    except Error as e:
        print(f"Erro de conexão: {e}")
    return None