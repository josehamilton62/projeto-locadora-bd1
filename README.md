# Projeto Final - Banco de Dados I

Este repositório contém a entrega do Projeto Final da disciplina de Banco de Dados I, integrando modelagem conceitual, implementação física no MySQL e uma aplicação interativa em Python.

**Tema Escolhido:** Tema 2 - Locadora de Veículos

## 1. Visão Geral do Projeto
O sistema foi projetado para gerenciar as operações fundamentais de uma locadora de veículos, permitindo o cadastro de frotas, registro de clientes e controle de locações com a adição de itens opcionais (como GPS, seguros e cadeiras de bebê). A aplicação foi construída visando segurança (proteção contra SQL Injection) e modularidade.

## 2. Decisões de Modelagem
O banco de dados foi modelado respeitando as regras de normalização, garantindo que o esquema esteja na Segunda Forma Normal (2FN) para evitar redundâncias e anomalias de atualização[cite: 9]. Abaixo estão as principais decisões estruturais:

*   **Entidades Principais:** O modelo conta com 6 entidades, superando o requisito mínimo de 4 entidades[cite: 9]. São elas: `Cliente`, `Veiculo`, `Categoria`, `Locacao`, `Opcional` e `Item_Locacao_Opcional`.
*   **Relacionamentos 1:N:** Implementamos fortes relacionamentos de um para muitos[cite: 9]. Destaca-se o vínculo entre `Veiculo` e `Locacao`, pois um mesmo veículo físico é alugado múltiplas vezes ao longo do tempo[cite: 9]. Também aplicamos 1:N entre `Categoria` e `Veiculo`, e `Cliente` e `Locacao`.
*   **Resolução do Relacionamento N:N:** Para atender à complexidade exigida, modelamos a possibilidade de uma locação possuir vários itens extras, e um mesmo tipo de item extra estar presente em várias locações. Esse cenário N:N foi resolvido através da entidade associativa `Item_Locacao_Opcional`. 
*   **Chave Primária Própria:** A entidade associativa `Item_Locacao_Opcional` possui sua própria chave primária (`id_item_locacao`), cumprindo rigorosamente a exigência de não utilizar uma chave composta para eventos que podem se repetir ao longo do tempo[cite: 9].

## 3. Diagrama Entidade-Relacionamento (DER)
A modelagem foi desenhada utilizando a notação *Crow's Foot* (Pé de Galinha)[cite: 9]. 

![DER do projeto](der/der_locadora.png)

## 4. Estrutura do Repositório
A organização das pastas obedece à padronização definida para a entrega[cite: 9]:

*   `/sql`: Contém o script `script_criacao_locadora.sql` com a DDL (criação do banco, tabelas e restrições) e a DML (massa de testes com 10 a 15 linhas)[cite: 9].
*   `/python`: Contém a aplicação interativa em Python. O código foi modularizado em diferentes arquivos (`main.py`, `conexao.py`, `consultas.py` e `operacoes.py`) para aplicar as boas práticas de programação.
*   `/der`: Diretório destinado ao armazenamento da imagem exportada do diagrama lógico.

## 5. Como Executar a Aplicação
1. Execute o script contido na pasta `/sql` em seu servidor MySQL para estruturar o banco `locadora_bd1` e popular os dados de teste.
2. Certifique-se de possuir a biblioteca de conexão instalada no seu ambiente Python:
   `pip install mysql-connector-python`
3. Ajuste as credenciais de acesso (`user` e `password`) no arquivo `python/conexao.py`.
4. Pelo terminal, navegue até a pasta `python/` e execute o sistema:
   `python main.py`