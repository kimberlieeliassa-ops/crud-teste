-- Cria o banco de dados se ele ainda não existir
create database if not exists achados_perdidos;

-- Seleciona o banco de dados para uso
use achados_perdidos;

-- Cria a tabela de itens
create table itens (
	id int auto_increment primary key,
    titulo varchar(100) not null,
    descricao text,
    local_encontrado varchar(100) not null,
    data_encontro date not null,
    status enum ('Disponivel', 'Devolvido') not null default 'Disponivel',
    retirado_por varchar(100) default null
);

-- Insere exemplos iniciais na tabela
insert into itens (titulo, descricao, local_encontrado, data_encontro) values
('Garrafa Térmica Azul', 'Marca Stanley com adesivo de foguete', 'Quadra de esportes', '2026-11-20'),
('Caderno de Cálculo', 'Capa preta, espiral, sem nome', 'laboratório 03', '2026-11-21'),
('Casaco Moletom Cinza', 'Tamanho M, encontrado na cadeira', 'Auditório', '2026-11-22');

-- Exibe todos os itens cadastrados
select * from itens