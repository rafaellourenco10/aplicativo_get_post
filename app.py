from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

# ──────────────────────────────────────────
# Banco de dados em memória (simulado)
# ──────────────────────────────────────────
usuarios = [
    {"id": 1, "nome": "Ana Silva",    "email": "ana@email.com",    "curso": "Análise e Desenvolvimento de Sistemas"},
    {"id": 2, "nome": "Bruno Costa",  "email": "bruno@email.com",  "curso": "Ciência da Computação"},
    {"id": 3, "nome": "Carla Mendes", "email": "carla@email.com",  "curso": "Engenharia de Software"},
]

produtos = []
proximo_id = 1


# ──────────────────────────────────────────
# ROTA 1 — GET /
# Mensagem inicial / boas-vindas
# ──────────────────────────────────────────
@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "mensagem": "Bem-vindo à API Flask! 🚀",
        "versao": "1.0.0",
        "rotas_disponiveis": {
            "GET  /":          "Mensagem inicial",
            "GET  /usuarios":  "Lista todos os usuários",
            "POST /produto":   "Cadastra um novo produto",
            "GET  /produtos":  "Lista todos os produtos",
            "GET  /status":    "Verifica status da API",
        }
    }), 200


# ──────────────────────────────────────────
# ROTA 2 — GET /usuarios
# Retorna lista de usuários fictícios
# ──────────────────────────────────────────
@app.route("/usuarios", methods=["GET"])
def listar_usuarios():
    return jsonify({
        "total": len(usuarios),
        "usuarios": usuarios
    }), 200


# ──────────────────────────────────────────
# ROTA 3 — POST /produto
# Cadastra um novo produto via POST
# ──────────────────────────────────────────
@app.route("/produto", methods=["POST"])
def cadastrar_produto():
    global proximo_id

    dados = request.get_json()

    # Validação dos campos obrigatórios
    if not dados:
        return jsonify({"erro": "Nenhum dado enviado. Envie JSON no corpo da requisição."}), 400

    campos_obrigatorios = ["nome", "preco"]
    for campo in campos_obrigatorios:
        if campo not in dados:
            return jsonify({"erro": f"Campo obrigatório ausente: '{campo}'"}), 400

    # Cria o produto
    novo_produto = {
        "id":          proximo_id,
        "nome":        dados["nome"],
        "preco":       float(dados["preco"]),
        "descricao":   dados.get("descricao", "Sem descrição"),
        "cadastrado_em": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
    }

    produtos.append(novo_produto)
    proximo_id += 1

    return jsonify({
        "mensagem": "Produto cadastrado com sucesso!",
        "produto": novo_produto
    }), 201


# ──────────────────────────────────────────
# ROTA EXTRA — GET /produtos
# Lista todos os produtos cadastrados
# ──────────────────────────────────────────
@app.route("/produtos", methods=["GET"])
def listar_produtos():
    return jsonify({
        "total": len(produtos),
        "produtos": produtos
    }), 200


# ──────────────────────────────────────────
# ROTA EXTRA — GET /status
# Verifica se a API está rodando
# ──────────────────────────────────────────
@app.route("/status", methods=["GET"])
def status():
    return jsonify({
        "status":     "online ✅",
        "horario":    datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "tecnologia": "Python + Flask"
    }), 200


# ──────────────────────────────────────────
# Inicialização
# ──────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)
