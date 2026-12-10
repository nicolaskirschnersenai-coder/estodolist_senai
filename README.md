# EsToDoList

> Sistema web para organizar tarefas, permitindo cadastrar, visualizar, editar, concluir e excluir atividades com categorias, prazos e prioridades.

**Autor:** Nicolas Henrique  
**Projeto:** EsToDoList Web

---

## Sobre o projeto

O EsToDoList é uma aplicação web desenvolvida para ajudar na organização e no acompanhamento de tarefas. Cada atividade pode conter nome, descrição, categoria, prazo e prioridade. O sistema apresenta as tarefas cadastradas e oferece opções para editar, excluir e alterar o status das atividades.

O acesso às páginas internas é protegido por uma tela de login. Após entrar no sistema, o usuário pode gerenciar suas tarefas e sair da conta pela opção disponível na barra de navegação.

## Funcionalidades

- [x] Entrar no sistema por meio de e-mail e senha.
- [x] Encerrar a sessão (logout).
- [x] Proteger as páginas internas, redirecionando usuários não autenticados para o login.
- [x] Cadastrar tarefas com nome, descrição, categoria, prazo e prioridade.
- [x] Listar as tarefas cadastradas.
- [x] Exibir categoria, prazo, prioridade e status de cada tarefa.
- [x] Validar os campos do formulário.
- [x] Concluir tarefas.
- [x] Editar tarefas existentes.
- [x] Excluir tarefas com uma tela de confirmação.
- [ ] Desconcluir tarefas e retornar o status para Pendente. A função correspondente existe em `database.py`, mas a rota de `app.py` possui um conflito de nomes que precisa ser corrigido.
- [x] Exibir uma página personalizada para erros 404.
- [ ] Publicar o sistema na internet (deploy).

## Telas

O projeto contém os templates das telas de login, lista de tarefas, formulário de cadastro/edição e confirmação de exclusão. Também possui uma imagem para a página de erro 404 em `static/img/erro404.webp`.

Ainda não foram incluídas capturas de tela das páginas principais no projeto.

## Tecnologias usadas

| Parte | Tecnologia |
|---|---|
| Linguagem | Python 3 |
| Framework web | Flask |
| Páginas e templates | HTML e Jinja |
| Estilo | Tailwind CSS via CDN |
| Banco de dados | MySQL |
| Conexão com o banco | mysql-connector-python |
| Controle de versão | Git |

## Como rodar no seu computador

### O que você precisa ter instalado

- Python 3
- MySQL Server
- MySQL Workbench (recomendado para executar os arquivos SQL)

### Passo a passo

**1. Obtenha o projeto**

Baixe ou clone o repositório e abra a pasta `estodolistweb` no terminal ou no VS Code.

**2. Instale as bibliotecas necessárias**

No terminal, execute:

```bash
python -m pip install Flask mysql-connector-python
```

**3. Crie o banco de dados**

Abra o MySQL Workbench, carregue o arquivo `script.sql` e execute o script. Ele cria o banco `estodolist` e a tabela `tarefa`.

> **Atenção:** o arquivo `script.sql` começa apagando o banco `estodolist`, caso ele já exista. Executá-lo novamente pode apagar as tarefas armazenadas nesse banco.

**4. Configure a conexão com o MySQL**

No arquivo `database.py`, dentro da função `conectar()`, confira os valores de `host`, `user`, `password` e `database`. Eles precisam corresponder à configuração do MySQL instalado no seu computador.

**5. (Opcional) Insira tarefas de exemplo**

Depois de criar o banco e a tabela, você pode executar o arquivo `tarefas.sql` no MySQL Workbench para inserir tarefas de demonstração.

> O arquivo `tarefas.sql` também altera o tamanho da coluna `nomeTarefa` para 150 caracteres. O validador de `app.py`, porém, limita o nome a 30 caracteres. Além disso, os valores de prioridade usados nos arquivos SQL e no Python precisam ser padronizados antes de utilizar os dados de exemplo.

**6. Execute a aplicação**

Na pasta que contém o arquivo `app.py`, execute:

```bash
python app.py
```

**7. Abra o sistema no navegador**

Acesse:

```text
http://localhost:5000
```

As credenciais de acesso de teste estão definidas pelas constantes `ADMIN_EMAIL` e `ADMIN_SENHA`, no início do arquivo `app.py`. Não publique credenciais reais no repositório.

## Estrutura do projeto

```text
estodolistweb/
├── app.py
├── database.py
├── script.sql
├── tarefas.sql
├── teste_banco.py
├── static/
│   ├── style.css
│   └── img/
│       └── erro404.webp
└── templates/
    ├── base.html
    ├── _mensagens.html
    ├── index.html
    ├── formulario.html
    ├── confirmar_exclusao.html
    ├── login.html
    └── erro404.html
```

## Rotas do sistema

| Rota | Método | O que faz |
|---|---|---|
| `/` | GET | Exibe a lista de tarefas cadastradas. |
| `/login` | GET e POST | Exibe o formulário e verifica as credenciais de acesso. |
| `/logout` | GET | Encerra a sessão e retorna para a tela de login. |
| `/adicionar` | GET e POST | Exibe o formulário e cadastra uma nova tarefa. |
| `/editar/<id>` | GET e POST | Exibe o formulário preenchido e salva as alterações da tarefa. |
| `/concluir/<id>` | POST | Altera o status da tarefa para Concluída. |
| `/desconcluir/<id>` | POST | Deve retornar o status da tarefa para Pendente. A implementação atual precisa do ajuste de nomes indicado na seção de limitações. |
| `/excluir/<id>` | GET e POST | Exibe a confirmação e exclui a tarefa. |

## Banco de dados

O banco utilizado pelo projeto é `estodolist`, que contém a tabela `tarefa`.

| Coluna | Tipo no `script.sql` | Observação |
|---|---|---|
| `idTarefa` | INT | Chave primária com incremento automático. |
| `nomeTarefa` | VARCHAR(30) | Obrigatório no script inicial. O arquivo `tarefas.sql` altera esse limite para 150. |
| `descricao` | VARCHAR(100) | Descrição opcional da tarefa. |
| `categoria` | VARCHAR(30) | Categoria da atividade. |
| `dataPrazo` | DATE | Prazo da tarefa. |
| `prioridade` | ENUM | Valores declarados no script: `ALTA`, `MEDIA` e `Baixa`. |
| `status` | ENUM | `Pendente`, `Concluída` ou `Não realizada`. O padrão é `Pendente`. |

O arquivo `database.py` contém as funções responsáveis por conectar ao MySQL e executar as operações de inserir, consultar, buscar, alterar, concluir, desconcluir e excluir tarefas.

O arquivo `teste_banco.py` permite verificar a consulta de tarefas: ele exibe a quantidade de registros encontrados e os dados retornados pelo banco.

## Validações do formulário

O arquivo `app.py` contém a função `validar_tarefa()`, responsável por verificar os dados recebidos antes do cadastro ou da edição.

- **Nome:** deve ter de 5 a 30 caracteres e não pode conter somente números.
- **Descrição:** pode ter até 100 caracteres.
- **Categoria:** deve ter de 5 a 30 caracteres e não pode conter somente números.
- **Prioridade:** deve corresponder a `ALTA`, `MEDIA` ou `BAIXA`.
- **Prazo:** deve ser uma data válida e não pode estar no passado ao cadastrar uma tarefa. Na edição, o prazo que já estava salvo pode ser mantido.

## Implementação do status das tarefas

O sistema utiliza os status `Pendente`, `Concluída` e `Não realizada`. Na lista de tarefas, o botão de ação muda conforme o status: tarefas que ainda não estão concluídas exibem a opção **Concluir**, enquanto tarefas concluídas exibem **Desconcluir**.

Em `database.py`, a função `concluir_tarefa()` atualiza o status para `Concluída`, e a função `desconcluir_tarefa()` atualiza para `Pendente`. No entanto, em `app.py`, a função que atende à rota `/desconcluir/<id>` também recebeu o nome `desconcluir_tarefa`. Isso sobrescreve a referência importada do banco e causa um conflito na chamada. O nome da função da rota deve ser diferente do nome da função importada.

## Limitações conhecidas

- O sistema possui apenas um acesso administrativo definido diretamente em `app.py`; ainda não há cadastro de usuários.
- A chave secreta da sessão e os dados de conexão com o MySQL estão definidos diretamente nos arquivos Python. Antes de publicar o projeto, devem ser configurados por variáveis de ambiente.
- O limite do nome da tarefa diverge entre o validador de `app.py` (30 caracteres) e a alteração feita por `tarefas.sql` (150 caracteres).
- Os valores de prioridade não estão padronizados entre `app.py`, `script.sql` e `tarefas.sql` (`BAIXA`/`Baixa` e `MEDIA`/`MÉDIA`). É necessário uniformizá-los para evitar inconsistências.
- A rota de desconclusão precisa do ajuste de nomes descrito na seção anterior.
- O projeto ainda não foi publicado na internet.

## Próximos passos

- [ ] Corrigir o conflito de nomes na rota de desconclusão.
- [ ] Padronizar os valores de prioridade no Python e nos arquivos SQL.
- [ ] Definir um único limite para o nome da tarefa no formulário e no banco de dados.
- [ ] Proteger a chave secreta e as credenciais do banco usando variáveis de ambiente.
- [ ] Adicionar filtros para localizar tarefas por categoria, prioridade ou status.
- [ ] Incluir capturas de tela das principais páginas.
- [ ] Publicar o sistema na internet (deploy).

## Autor

**Nicolas Henrique**

---

Projeto desenvolvido para fins acadêmicos e de estudo.
