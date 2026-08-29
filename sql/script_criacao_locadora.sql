-- ==============================================================================
-- PROJETO FINAL - BANCO DE DADOS I
-- Tema 2: Locadora de Veículos
-- ==============================================================================

CREATE DATABASE IF NOT EXISTS locadora_bd1;
USE locadora_bd1;

-- 1. Criação das Tabelas (DDL)

CREATE TABLE categoria (
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    nome_categoria VARCHAR(50) NOT NULL,
    valor_diaria_base DECIMAL(10,2) NOT NULL
);

CREATE TABLE veiculo (
    id_veiculo INT AUTO_INCREMENT PRIMARY KEY,
    placa VARCHAR(10) NOT NULL UNIQUE,
    modelo VARCHAR(100) NOT NULL,
    ano_fabricacao INT NOT NULL,
    id_categoria INT NOT NULL,
    FOREIGN KEY (id_categoria) REFERENCES categoria(id_categoria)
);

CREATE TABLE cliente (
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cpf VARCHAR(14) NOT NULL UNIQUE,
    cnh VARCHAR(20) NOT NULL UNIQUE,
    telefone VARCHAR(20) NOT NULL
);

CREATE TABLE locacao (
    id_locacao INT AUTO_INCREMENT PRIMARY KEY,
    data_inicio DATE NOT NULL,
    data_fim DATE NOT NULL,
    valor_total DECIMAL(10,2) NOT NULL,
    id_cliente INT NOT NULL,
    id_veiculo INT NOT NULL,
    FOREIGN KEY (id_cliente) REFERENCES cliente(id_cliente),
    FOREIGN KEY (id_veiculo) REFERENCES veiculo(id_veiculo)
);

CREATE TABLE opcional (
    id_opcional INT AUTO_INCREMENT PRIMARY KEY,
    descricao VARCHAR(100) NOT NULL,
    valor_diaria_opcional DECIMAL(10,2) NOT NULL
);

CREATE TABLE item_locacao_opcional (
    id_item_locacao INT AUTO_INCREMENT PRIMARY KEY,
    id_locacao INT NOT NULL,
    id_opcional INT NOT NULL,
    quantidade INT NOT NULL,
    FOREIGN KEY (id_locacao) REFERENCES locacao(id_locacao),
    FOREIGN KEY (id_opcional) REFERENCES opcional(id_opcional)
);

-- 2. Inserção de Massa de Dados (DML)
-- Inserindo categorias
INSERT INTO categoria (nome_categoria, valor_diaria_base) VALUES
('Hatch Compacto', 80.00),
('Sedan Médio', 120.00),
('SUV', 180.00),
('Picape', 200.00),
('Van', 250.00);

-- Inserindo veículos (10 linhas)
INSERT INTO veiculo (placa, modelo, ano_fabricacao, id_categoria) VALUES
('ABC-1234', 'Fiat Mobi', 2023, 1),
('XYZ-9876', 'Hyundai HB20', 2024, 1),
('DEF-5678', 'Toyota Corolla', 2023, 2),
('GHI-9012', 'Honda Civic', 2022, 2),
('JKL-3456', 'Jeep Compass', 2024, 3),
('MNO-7890', 'VW T-Cross', 2023, 3),
('PQR-1234', 'Fiat Toro', 2023, 4),
('STU-5678', 'Toyota Hilux', 2024, 4),
('VWX-9012', 'Renault Master', 2021, 5),
('YZA-3456', 'Chevrolet Onix', 2024, 1);

-- Inserindo clientes (10 linhas)
INSERT INTO cliente (nome, cpf, cnh, telefone) VALUES
('Ana Silva', '111.111.111-11', '12345678901', '(11) 91111-1111'),
('Bruno Costa', '222.222.222-22', '12345678902', '(11) 92222-2222'),
('Carlos Souza', '333.333.333-33', '12345678903', '(11) 93333-3333'),
('Daniela Lima', '444.444.444-44', '12345678904', '(11) 94444-4444'),
('Eduardo Gomes', '555.555.555-55', '12345678905', '(11) 95555-5555'),
('Fernanda Alves', '666.666.666-66', '12345678906', '(11) 96666-6666'),
('Gustavo Rocha', '777.777.777-77', '12345678907', '(11) 97777-7777'),
('Helena Martins', '888.888.888-88', '12345678908', '(11) 98888-8888'),
('Igor Ribeiro', '999.999.999-99', '12345678909', '(11) 99999-9999'),
('Juliana Mendes', '000.000.000-00', '12345678910', '(11) 90000-0000');

-- Inserindo opcionais
INSERT INTO opcional (descricao, valor_diaria_opcional) VALUES
('GPS Integrado', 15.00),
('Cadeira de Bebê', 25.00),
('Assento de Elevação', 20.00),
('Seguro Total Plus', 50.00),
('Condutor Adicional', 30.00);

-- Inserindo locações (10 linhas)
INSERT INTO locacao (data_inicio, data_fim, valor_total, id_cliente, id_veiculo) VALUES
('2026-08-01', '2026-08-05', 400.00, 1, 1),
('2026-08-02', '2026-08-04', 360.00, 2, 3),
('2026-08-05', '2026-08-10', 900.00, 3, 5),
('2026-08-10', '2026-08-12', 160.00, 4, 2),
('2026-08-11', '2026-08-15', 800.00, 5, 7),
('2026-08-12', '2026-08-20', 2000.00, 6, 9),
('2026-08-15', '2026-08-17', 240.00, 7, 4),
('2026-08-18', '2026-08-25', 1260.00, 8, 6),
('2026-08-20', '2026-08-22', 160.00, 9, 10),
('2026-08-22', '2026-08-28', 1200.00, 10, 8);

-- Inserindo itens opcionais nas locações (10 linhas)
INSERT INTO item_locacao_opcional (id_locacao, id_opcional, quantidade) VALUES
(1, 4, 1), -- Locacao 1 pegou Seguro
(2, 1, 1), -- Locacao 2 pegou GPS
(3, 2, 2), -- Locacao 3 pegou 2 cadeiras de bebe
(3, 4, 1), -- Locacao 3 pegou Seguro
(5, 5, 1), -- Locacao 5 pegou Condutor Adicional
(6, 4, 1), -- Locacao 6 pegou Seguro
(8, 1, 1), -- Locacao 8 pegou GPS
(8, 3, 1), -- Locacao 8 pegou Assento
(9, 4, 1), -- Locacao 9 pegou Seguro
(10, 5, 1); -- Locacao 10 pegou Condutor Adicional