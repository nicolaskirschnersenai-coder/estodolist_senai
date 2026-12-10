-- Aumentar o limite de caracteres do nome da tarefa
ALTER TABLE tarefa
MODIFY COLUMN nomeTarefa VARCHAR(150) NOT NULL;

-- Inserir as 10 tarefas
INSERT INTO tarefa (
    nomeTarefa,
    descricao,
    categoria,
    dataPrazo,
    prioridade,
    status
)
VALUES
(
    'Trabalho de História',
    'Capítulo 4 e resumo de 2 páginas',
    'Escola',
    '2026-12-10',
    'ALTA',
    'Pendente'
),
(
    'Estudar para a prova de Matemática',
    'Revisar funções, equações e resolver exercícios',
    'Escola',
    '2026-11-20',
    'ALTA',
    'Pendente'
),
(
    'Entregar projeto no GitHub',
    'Finalizar o código, organizar os arquivos e publicar o projeto',
    'Programação',
    '2026-11-18',
    'ALTA',
    'Pendente'
),
(
    'Atividade de Banco de Dados',
    'Criar comandos SQL de INSERT, UPDATE, DELETE e SELECT',
    'Curso Técnico',
    '2026-11-19',
    'ALTA',
    'Pendente'
),
(
    'Estudar Python',
    'Revisar listas, tuplas, conjuntos e dicionários',
    'Programação',
    '2026-11-25',
    'MÉDIA',
    'Pendente'
),
(
    'Finalizar trabalho de Marketing',
    'Pesquisar uma empresa e identificar mercado, segmento e nicho',
    'Escola',
    '2026-11-27',
    'MÉDIA',
    'Pendente'
),
(
    'Praticar HTML e CSS',
    'Desenvolver uma página web responsiva',
    'Programação',
    '2026-12-02',
    'MÉDIA',
    'Pendente'
),
(
    'Organizar materiais escolares',
    'Separar cadernos, atividades e conteúdos das aulas',
    'Pessoal',
    '2026-11-21',
    'BAIXA',
    'Pendente'
),
(
    'Revisar conteúdo de SQL',
    'Estudar SELECT, WHERE, JOIN e normalização',
    'Curso Técnico',
    '2026-11-23',
    'ALTA',
    'Pendente'
),
(
    'Finalizar atividade de Excel',
    'Resolver exercícios utilizando SOMA, MÉDIA e SE',
    'Escola',
    '2026-11-30',
    'MÉDIA',
    'Pendente'
);

-- Consultar todas as tarefas cadastradas
SELECT * FROM tarefa;