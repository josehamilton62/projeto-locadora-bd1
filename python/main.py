from consultas import (
    consultar_veiculos_por_categoria,
    consultar_historico_locacoes_cliente,
    consultar_opcionais_por_locacao
)
from operacoes import (
    inserir_nova_categoria,
    atualizar_valor_categoria,
    deletar_categoria
)

def exibir_menu():
    print("\n" + "="*40)
    print("🚘 SISTEMA DE LOCADORA (Painel de Controle)")
    print("="*40)
    print("1. Inserir nova categoria")
    print("2. Atualizar valor de uma categoria")
    print("3. Deletar uma categoria")
    print("4. Consultar veículos por categoria")
    print("5. Consultar histórico de locações de cliente")
    print("6. Consultar itens opcionais de uma locação")
    print("0. Sair")
    print("="*40)

def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            nome = input("Digite o nome da nova categoria: ")
            try:
                valor = float(input("Digite o valor da diária base (ex: 150.00): "))
                inserir_nova_categoria(nome, valor)
            except ValueError:
                print("\n[ERRO] Valor inválido. Digite um número.")

        elif opcao == '2':
            try:
                id_cat = int(input("Digite o ID da categoria que deseja atualizar: "))
                novo_valor = float(input("Digite o novo valor da diária: "))
                atualizar_valor_categoria(id_cat, novo_valor)
            except ValueError:
                print("\n[ERRO] ID ou Valor inválido.")

        elif opcao == '3':
            try:
                id_cat = int(input("Digite o ID da categoria que deseja deletar: "))
                deletar_categoria(id_cat)
            except ValueError:
                print("\n[ERRO] ID inválido. Digite um número inteiro.")

        elif opcao == '4':
            nome_categoria = input("Digite o nome da categoria para buscar veículos: ")
            consultar_veiculos_por_categoria(nome_categoria)

        elif opcao == '5':
            cpf = input("Digite o CPF do cliente (apenas números ou no formato salvo no BD): ")
            consultar_historico_locacoes_cliente(cpf)

        elif opcao == '6':
            try:
                id_loc = int(input("Digite o ID da locação: "))
                consultar_opcionais_por_locacao(id_loc)
            except ValueError:
                print("\n[ERRO] ID inválido. Digite um número inteiro.")

        elif opcao == '0':
            print("\nEncerrando o sistema. Até logo!")
            break

        else:
            print("\n[ERRO] Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()