# 🚀 API Flask — Atividade Prática

API simples desenvolvida com Python e Flask para demonstrar conceitos de rotas, métodos HTTP e retorno de dados em JSON.

---

## 📦 Instalação

```bash
# 1. Instalar o Flask
pip install flask

# ou usando o arquivo de dependências
pip install -r requirements.txt
```

---

## ▶️ Como executar

```bash
python app.py
```

A API ficará disponível em: **http://127.0.0.1:5000**

---

## 🗺️ Rotas disponíveis

| Método | Rota        | Descrição                        |
|--------|-------------|----------------------------------|
| GET    | `/`         | Mensagem inicial / boas-vindas   |
| GET    | `/usuarios` | Lista usuários fictícios         |
| POST   | `/produto`  | Cadastra um novo produto         |
| GET    | `/produtos` | Lista todos os produtos          |
| GET    | `/status`   | Verifica se a API está no ar     |

---

## 🧪 Testando com cURL

### GET — Mensagem inicial
```bash
curl http://127.0.0.1:5000/
```

### GET — Listar usuários
```bash
curl http://127.0.0.1:5000/usuarios
```

### POST — Cadastrar produto
```bash
curl -X POST http://127.0.0.1:5000/produto \
     -H "Content-Type: application/json" \
     -d '{"nome": "Notebook", "preco": 3500.00, "descricao": "Notebook 16GB RAM"}'
```

### GET — Listar produtos cadastrados
```bash
curl http://127.0.0.1:5000/produtos
```

---

## 📋 Exemplos de resposta JSON

### GET /usuarios
```json
{
  "total": 3,
  "usuarios": [
    {"id": 1, "nome": "Ana Silva", "email": "ana@email.com", "curso": "ADS"},
    ...
  ]
}
```

### POST /produto (sucesso)
```json
{
  "mensagem": "Produto cadastrado com sucesso!",
  "produto": {
    "id": 1,
    "nome": "Notebook",
    "preco": 3500.0,
    "descricao": "Notebook 16GB RAM",
    "cadastrado_em": "13/04/2026 10:30:00"
  }
}
```

### POST /produto (erro — campo faltando)
```json
{
  "erro": "Campo obrigatório ausente: 'preco'"
}
```

---

## 🛠️ Tecnologias
- **Python 3.x**
- **Flask 3.x**
