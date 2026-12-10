
import os
from datetime import date
from flask import Flask, render_template, request, session, redirect, flash
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env no ambiente local.
load_dotenv()

from database import (
    consultar_tarefas,
    inserir_tarefa,
    buscar_tarefa,
    concluir_tarefa,
    alterar_tarefa,
    apagar_tarefa,
    desconcluir_tarefa
)

app = Flask(__name__)
SECRET_KEY = os.getenv("SECRET_KEY")

if not SECRET_KEY:
    raise RuntimeError(
        "A variável SECRET_KEY não foi configurada. "
        "Crie um arquivo .env com base no .env.example ou configure "
        "SECRET_KEY nas variáveis de ambiente do servidor."
    )

app.secret_key = SECRET_KEY

# Dados de acesso do ADMIN
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "")
ADMIN_SENHA = os.getenv("ADMIN_SENHA", "")

CATEGORIAS = [
    "Escola",
    "Trabalho",
    "Projetos",
    "Pessoal",
    "Saúde",
    "Outros"
]


# FUNÇÃO PARA VALIDAR AS TAREFAS
def validar_tarefa(nome, descricao, categoria, prazo, prioridade, prazo_atual=None):

    erros = []

    if len(nome) < 5 or len(nome) > 30 or nome.isdigit():
        erros.append("Nome: de 5 a 30 caracteres, não só números.")

    if len(descricao) > 100:
        erros.append("Descrição: no máximo 100 caracteres.")

    # Verifica se a categoria pertence às opções disponíveis
    if categoria not in CATEGORIAS:
        erros.append("Categoria inválida.")

    if prioridade not in ("ALTA", "MEDIA", "BAIXA"):
        erros.append("Prioridade inválida.")

    # Validar o prazo
    try:
        data_prazo = date.fromisoformat(prazo)

        if data_prazo < date.today() and prazo != prazo_atual:
            erros.append("Prazo: A data não pode estar no passado.")

    except (ValueError, TypeError):
        erros.append("Prazo: Informe uma data válida.")

    return erros


# PROTEÇÃO DAS ROTAS
@app.before_request
def proteger_rotas():

    publicas = ("login", "static")

    if request.endpoint not in publicas and not session.get("login"):
        return redirect("/login")


# ROTA PRINCIPAL
@app.route("/")
def index():

    tarefas = consultar_tarefas()

    return render_template("index.html", tarefas=tarefas)


# ROTA DE LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():

    if session.get("login"):
        return redirect("/")

    if request.method == "GET":
        return render_template("login.html")

    email = request.form.get("email", "").strip()
    senha = request.form.get("senha", "")

    if ADMIN_EMAIL and ADMIN_SENHA and email == ADMIN_EMAIL and senha == ADMIN_SENHA:

        session["login"] = True

        flash("Login realizado com sucesso!")

        return redirect("/")

    else:

        return render_template(
            "login.html",
            msgerro="E-mail ou senha incorretos!"
        )


# ROTA DE LOGOUT
@app.route("/logout")
def logout():

    session.clear()

    flash("Você saiu do sistema.")

    return redirect("/login")


# TRATAMENTO DE ERRO 404
@app.errorhandler(404)
def not_found(erro):

    return render_template("erro404.html"), 404


# ROTA PARA ADICIONAR TAREFAS
@app.route("/adicionar", methods=["GET", "POST"])
def adicionar():

    if request.method == "GET":

        return render_template(
            "formulario.html",
            categorias=CATEGORIAS,
            dados={},
            erros=[]
        )

    # Receber os dados do formulário
    nome_tarefa = request.form.get("nome_tarefa", "").strip()
    descricao = request.form.get("descricao", "").strip()
    categoria = request.form.get("categoria", "").strip()
    data_prazo = request.form.get("data_prazo", "")
    prioridade = request.form.get("prioridade", "")

    # Validar os dados
    erros = validar_tarefa(
        nome_tarefa,
        descricao,
        categoria,
        data_prazo,
        prioridade
    )

    if erros:

        return render_template(
            "formulario.html",
            categorias=CATEGORIAS,
            dados=request.form,
            erros=erros
        )

    # Salvar no banco de dados
    if inserir_tarefa(
        nome_tarefa,
        descricao,
        categoria,
        data_prazo,
        prioridade
    ):

        flash("Tarefa adicionada com sucesso!")

    else:

        flash("Não foi possível salvar. Confira a conexão com o banco.")

    return redirect("/")


# ROTA PARA CONCLUIR TAREFAS
@app.route("/concluir/<int:idtarefa>", methods=["POST"])
def concluir(idtarefa):

    tarefa = buscar_tarefa(idtarefa)

    if tarefa is None or tarefa["status"] == "Concluída":

        flash("Não há o que concluir nessa tarefa.")

    elif concluir_tarefa(idtarefa):

        flash("Tarefa concluída. Bom trabalho!")

    else:

        flash("Não foi possível concluir a tarefa.")

    return redirect("/")


# ROTA PARA DESCONCLUIR TAREFAS
@app.route("/desconcluir/<int:idtarefa>", methods=["POST"])
def desconcluir(idtarefa):

    tarefa = buscar_tarefa(idtarefa)

    if tarefa is None or tarefa["status"] == "Pendente":

        flash("Não há o que desconcluir nessa tarefa.")

    elif desconcluir_tarefa(idtarefa):

        flash("Tarefa desconcluída. Bom trabalho!")

    else:

        flash("Não foi possível desconcluir a tarefa.")

    return redirect("/")


# ROTA PARA EXCLUIR TAREFAS
@app.route("/excluir/<int:idtarefa>", methods=["GET", "POST"])
def excluir(idtarefa):

    tarefa = buscar_tarefa(idtarefa)

    if tarefa is None:

        flash("Tarefa não encontrada.")

        return redirect("/")

    if request.method == "GET":

        return render_template(
            "confirmar_exclusao.html",
            tarefa=tarefa
        )

    if apagar_tarefa(idtarefa):

        flash("Tarefa excluída.")

    return redirect("/")


# ROTA PARA EDITAR TAREFAS
@app.route("/editar/<int:idtarefa>", methods=["GET", "POST"])
def editar(idtarefa):

    tarefa = buscar_tarefa(idtarefa)

    if tarefa is None:

        flash("Tarefa não encontrada.")

        return redirect("/")

    if request.method == "GET":

        return render_template(
            "formulario.html",
            categorias=CATEGORIAS,
            dados=tarefa,
            erros=[]
        )

    # Receber os dados do formulário
    nome_tarefa = request.form.get("nome_tarefa", "").strip()

    nome_tarefa = nome_tarefa or tarefa["nome_tarefa"]

    descricao = request.form.get("descricao", "").strip()

    categoria = request.form.get("categoria", "").strip()

    prazo_atual = tarefa["data_prazo"].isoformat()

    data_prazo = request.form.get("data_prazo", "") or prazo_atual

    prioridade = request.form.get("prioridade", "") or tarefa["prioridade"]

    # Validar os dados
    erros = validar_tarefa(
        nome_tarefa,
        descricao,
        categoria,
        data_prazo,
        prioridade,
        prazo_atual
    )

    if erros:

        return render_template(
            "formulario.html",
            categorias=CATEGORIAS,
            dados=request.form,
            erros=erros
        )

    # Atualizar no banco de dados
    if alterar_tarefa(
        idtarefa,
        nome_tarefa,
        descricao,
        categoria,
        data_prazo,
        prioridade
    ):

        flash("Tarefa atualizada com sucesso!")

    else:

        flash("Não foi possível atualizar a tarefa.")

    return redirect("/")


# EXECUTAR A APLICAÇÃO
if __name__ == "__main__":

    app.run(debug=False, host="0.0.0.0", port=int(os.getenv("PORT", 5000)))
