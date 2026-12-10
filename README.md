# EsToDoList

> Sistema web para organizar tarefas, permitindo cadastrar, visualizar, editar, concluir e excluir atividades com categorias, prazos e prioridades.

**Autor:** Nicolas Henrique  
**Projeto:** EsToDoList Web

---

## Sobre o projeto

O EsToDoList é uma aplicação web desenvolvida para ajudar na organização e no acompanhamento de tarefas. Cada atividade pode conter nome, descrição, categoria, prazo e prioridade. O sistema apresenta as tarefas cadastradas e oferece opções para editar, excluir e alterar o status das atividades.

O acesso às páginas internas é protegido por uma tela de login. As credenciais administrativas, a chave de sessão e a conexão com o MySQL são configuradas por variáveis de ambiente, sem armazenar senhas no código-fonte.

## Funcionalidades

- [x] Login administrativo por e-mail e senha configurados no ambiente.
- [x] Encerrar a sessão (logout).
- [x] Proteger as páginas internas.
- [x] Cadastrar, listar, editar, concluir e excluir tarefas.
- [x] Validar os campos do formulário.
- [x] Exibir uma página personalizada para erros 404.

## Tecnologias usadas

| Parte | Tecnologia |
|---|---|
| Linguagem | Python 3 |
| Framework web | Flask |
| Templates | HTML e Jinja |
| Estilo | Tailwind CSS via CDN |
| Banco de dados | MySQL |
| Conexão com o banco | mysql-connector-python |
| Variáveis de ambiente locais | python-dotenv |

## Como configurar e executar localmente

### 1. Pré-requisitos

- Python 3
- MySQL Server
- MySQL Workbench (recomendado)

### 2. Instale as dependências

Na pasta do projeto, execute:

```bash
python -m pip install -r requirements.txt
```

### 3. Configure as variáveis de ambiente

Na raiz do projeto, faça uma cópia de `.env.example` e renomeie a cópia para `.env`.

Preencha o arquivo `.env` com os valores do seu ambiente:

```env
SECRET_KEY=coloque_uma_chave_aleatoria_longa
ADMIN_EMAIL=seu_email_de_login
ADMIN_SENHA=sua_senha_de_login

MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=sua_senha_do_mysql
MYSQL_DATABASE=estodolist
MYSQL_PORT=3306
```

- `SECRET_KEY`: chave aleatória usada para proteger as sessões do Flask.
- `ADMIN_EMAIL` e `ADMIN_SENHA`: credenciais do único acesso administrativo implementado.
- `MYSQL_HOST`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_DATABASE` e `MYSQL_PORT`: dados da conexão MySQL.

Não compartilhe seu arquivo `.env` e não o envie ao GitHub. Ele já está listado no `.gitignore`. O arquivo `.env.example` contém apenas nomes e exemplos de configuração, sem credenciais reais.

Para gerar uma chave secreta aleatória, você pode executar:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Copie o resultado para o campo `SECRET_KEY` do seu `.env`.

### 4. Crie o banco de dados

Abra o MySQL Workbench e execute `script.sql` para criar o banco e a tabela. Confira o conteúdo do script antes de executá-lo: se ele apagar e recriar o banco, os dados que já existirem serão perdidos.

### 5. (Opcional) Insira tarefas de exemplo

Depois de criar a estrutura do banco, confira e execute `tarefas.sql`, se desejar inserir dados de demonstração.

### 6. Execute a aplicação

```bash
python app.py
```

Abra no navegador:

```text
http://localhost:5000
```

## Configuração na Vercel

A Vercel não carrega automaticamente o arquivo `.env` que existe no seu computador. No projeto da Vercel, abra **Settings → Environment Variables** e cadastre, pelo menos, estas variáveis:

- `SECRET_KEY`
- `ADMIN_EMAIL`
- `ADMIN_SENHA`
- `MYSQL_HOST`
- `MYSQL_USER`
- `MYSQL_PASSWORD`
- `MYSQL_DATABASE`
- `MYSQL_PORT`

Use os dados de um banco MySQL acessível pela internet e selecione os ambientes necessários (por exemplo, Production). Depois de salvar as variáveis, faça um novo deploy para que elas sejam aplicadas.

**Importante:** não coloque valores reais de senhas ou chaves no GitHub, no README ou em mensagens. Configure esses valores diretamente na Vercel. O sistema depende de um banco MySQL externo quando está publicado; o MySQL instalado em `localhost` no seu computador não fica disponível para a Vercel.

## Estrutura principal

```text
estodolist_senai/
├── app.py
├── database.py
├── requirements.txt
├── .env.example
├── .gitignore
├── script.sql
├── tarefas.sql
├── static/
└── templates/
```

## Banco de dados

O banco utilizado é `estodolist`, com a tabela `tarefa`. A conexão é realizada em `database.py` e recebe os dados por variáveis de ambiente. A estrutura, os tipos e as restrições da tabela devem ser conferidos no arquivo `script.sql`.

## Observações

- O projeto implementa um único acesso administrativo por variáveis de ambiente; não há cadastro de múltiplos usuários.
- O arquivo `.env` é local e não deve ser versionado.
- O arquivo `.env.example` é um modelo de configuração e pode ficar no repositório.
- Para o deploy funcionar por completo, além da aplicação estar publicada, é necessário configurar as variáveis na Vercel e fornecer uma instância MySQL externa acessível pelo servidor.

## Autor

**Nicolas Henrique**

---

Projeto desenvolvido para fins acadêmicos e de estudo.
