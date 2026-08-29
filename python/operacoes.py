# operacoes.py
from conexao import conectar_banco
from mysql.connector import Error

def inserir_nova_categoria(nome, valor_base):
    """Insere uma nova categoria no banco de dados."""
    conexao = conectar_banco()
    if conexao:
        try:
            cursor = conexao.cursor()
            sql = "INSERT INTO categoria (nome_categoria, valor_diaria_base) VALUES (%s, %s);"
            cursor.execute(sql, (nome, valor_base))
            conexao.commit()
            print(f"\n[SUCESSO] Categoria '{nome}' inserida com sucesso! ID gerado: {cursor.lastrowid}")
        except Error as e:
            print(f"\n[ERRO] Falha ao inserir: {e}")
        finally:
            cursor.close()
            conexao.close()

def atualizar_valor_categoria(id_categoria, novo_valor):
    """Atualiza o valor base de uma categoria."""
    conexao = conectar_banco()
    if conexao:
        try:
            cursor = conexao.cursor()
            sql = "UPDATE categoria SET valor_diaria_base = %s WHERE id_categoria = %s;"
            cursor.execute(sql, (novo_valor, id_categoria))
            conexao.commit()
            print(f"\n[SUCESSO] Categoria #{id_categoria} atualizada para R${novo_valor}!")
        except Error as e:
            print(f"\n[ERRO] Falha ao atualizar: {e}")
        finally:
            cursor.close()
            conexao.close()

def deletar_categoria(id_categoria):
    """Remove uma categoria do banco de dados."""
    conexao = conectar_banco()
    if conexao:
        try:
            cursor = conexao.cursor()
            sql = "DELETE FROM categoria WHERE id_categoria = %s;"
            cursor.execute(sql, (id_categoria,))
            conexao.commit()
            if cursor.rowcount > 0:
                print(f"\n[SUCESSO] Categoria #{id_categoria} removida com sucesso!")
            else:
                print(f"\n[AVISO] Nenhuma categoria encontrada com o ID #{id_categoria}.")
        except Error as e:
            print(f"\n[ERRO] Falha ao deletar (Pode estar associada a um veículo): {e}")
        finally:
            cursor.close()
            conexao.close()