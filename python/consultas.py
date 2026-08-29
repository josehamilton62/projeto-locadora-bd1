from conexao import conectar_banco
from mysql.connector import Error

def consultar_veiculos_por_categoria(nome_categoria):
    """Busca veículos de uma categoria específica (SELECT com JOIN e WHERE)."""
    conexao = conectar_banco()
    if conexao:
        try:
            # O dictionary=True faz o resultado vir como um dicionário, facilitando a leitura no Python
            cursor = conexao.cursor(dictionary=True) 
            sql = """
                SELECT v.placa, v.modelo, v.ano_fabricacao, c.nome_categoria 
                FROM veiculo v
                JOIN categoria c ON v.id_categoria = c.id_categoria
                WHERE c.nome_categoria = %s;
            """
            cursor.execute(sql, (nome_categoria,))
            resultados = cursor.fetchall() # Puxa todas as linhas encontradas
            
            print(f"\n--- Veículos da Categoria: {nome_categoria} ---")
            if not resultados:
                print("Nenhum veículo encontrado.")
            for linha in resultados:
                print(f"Modelo: {linha['modelo']} | Placa: {linha['placa']} | Ano: {linha['ano_fabricacao']}")
        except Error as e:
            print(f"Erro na consulta: {e}")
        finally:
            cursor.close()
            conexao.close()

def consultar_historico_locacoes_cliente(cpf_cliente):
    """Busca o histórico de locações de um cliente pelo CPF (SELECT com JOIN e WHERE)."""
    conexao = conectar_banco()
    if conexao:
        try:
            cursor = conexao.cursor(dictionary=True)
            sql = """
                SELECT c.nome, l.data_inicio, l.data_fim, l.valor_total, v.modelo
                FROM locacao l
                JOIN cliente c ON l.id_cliente = c.id_cliente
                JOIN veiculo v ON l.id_veiculo = v.id_veiculo
                WHERE c.cpf = %s;
            """
            cursor.execute(sql, (cpf_cliente,))
            resultados = cursor.fetchall()
            
            print(f"\n--- Histórico de Locações (CPF: {cpf_cliente}) ---")
            if not resultados:
                print("Nenhuma locação encontrada para este cliente.")
            for linha in resultados:
                print(f"Cliente: {linha['nome']} | Veículo: {linha['modelo']} | Total: R${linha['valor_total']}")
        except Error as e:
            print(f"Erro na consulta: {e}")
        finally:
            cursor.close()
            conexao.close()

def consultar_opcionais_por_locacao(id_locacao):
    """Lista os opcionais extras contratados em uma locação específica (SELECT com JOIN e WHERE)."""
    conexao = conectar_banco()
    if conexao:
        try:
            cursor = conexao.cursor(dictionary=True)
            sql = """
                SELECT o.descricao, i.quantidade, o.valor_diaria_opcional
                FROM item_locacao_opcional i
                JOIN opcional o ON i.id_opcional = o.id_opcional
                WHERE i.id_locacao = %s;
            """
            cursor.execute(sql, (id_locacao,))
            resultados = cursor.fetchall()
            
            print(f"\n--- Opcionais da Locação #{id_locacao} ---")
            if not resultados:
                print("Nenhum item opcional encontrado para esta locação.")
            for linha in resultados:
                print(f"Item: {linha['descricao']} | Qtd: {linha['quantidade']} | Valor Diária: R${linha['valor_diaria_opcional']}")
        except Error as e:
            print(f"Erro na consulta: {e}")
        finally:
            cursor.close()
            conexao.close()