import os
from flask import Flask, render_template, request, redirect
from azure.data.tables import TableClient
from dotenv import load_dotenv
import uuid

load_dotenv()

app = Flask(__name__)

CONNECTION_STRING = os.getenv("AUTENTICACAO_AZURE")
TABLE_NAME = "Jogos"

# Inicializa o cliente da tabela
try:
    table_client = TableClient.from_connection_string(conn_str=CONNECTION_STRING, table_name=TABLE_NAME)
except Exception as e:
    print(f"Erro ao conectar na Azure: {e}")

@app.route('/')
def index():
    try:
        # Busca todas as entidades e converte para lista para facilitar a exibição
        jogos = list(table_client.list_entities())
    except Exception:
        jogos = []
    return render_template('index.html', jogos=jogos)

@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    nome_jogo = request.form.get('nome_jogo')
    categoria = request.form.get('categoria')
    opiniao = request.form.get('opiniao')
    autor = request.form.get('autor')

    entidade_jogo = {
        "PartitionKey": categoria,
        "RowKey": str(uuid.uuid4()),
        "NomeJogo": nome_jogo,
        "Opiniao": opiniao,
        "Autor": autor
    }

    try:
        table_client.create_entity(entity=entidade_jogo)
    except Exception as e:
        print(f"Erro ao salvar: {e}")

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)