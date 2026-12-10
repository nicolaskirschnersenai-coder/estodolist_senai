-- Dados de exemplo compatíveis com as restrições definidas em script.sql.
-- Não altera a estrutura nem os limites das colunas.

INSERT INTO tarefa (
    nomeTarefa,
    descricao,
    categoria,
    dataPrazo,
    prioridade,
    status
)
VALUES
('Trabalho de Historia', 'Capitulo 4 e resumo de 2 paginas', 'Escola', '2026-12-10', 'ALTA', 'Pendente'),
('Prova de Matematica', 'Revisar funcoes e resolver exercicios', 'Escola', '2026-12-12', 'ALTA', 'Pendente'),
('Projeto no GitHub', 'Finalizar e publicar o projeto', 'Projetos', '2026-12-13', 'ALTA', 'Pendente'),
('Atividade de Banco de Dados', 'Praticar comandos SQL', 'Escola', '2026-12-14', 'ALTA', 'Pendente'),
('Estudar Python', 'Revisar listas, tuplas e dicionarios', 'Projetos', '2026-12-15', 'MEDIA', 'Pendente'),
('Trabalho de Marketing', 'Pesquisar uma empresa e seu mercado', 'Trabalho', '2026-12-16', 'MEDIA', 'Pendente'),
('Praticar HTML e CSS', 'Criar uma pagina responsiva', 'Projetos', '2026-12-17', 'MEDIA', 'Pendente'),
('Organizar materiais', 'Separar cadernos e atividades', 'Pessoal', '2026-12-18', 'BAIXA', 'Pendente'),
('Revisar conteudo de SQL', 'Estudar SELECT, WHERE e JOIN', 'Escola', '2026-12-19', 'ALTA', 'Pendente'),
('Atividade de Excel', 'Resolver exercicios de formulas', 'Trabalho', '2026-12-20', 'MEDIA', 'Pendente');

SELECT * FROM tarefa;
