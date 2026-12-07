from flask import Flask, jsonify, make_response
from database import tabelas
from routes.autores import autores_bp
from routes.livros import livros_bp
from routes.auth import autenticacao_bp

# Desenvolvido por Vitor Wamburg

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "biblioteca-api-chave-secreta-troque-em-producao"

app.register_blueprint(autores_bp)
app.register_blueprint(livros_bp)
app.register_blueprint(autenticacao_bp)

tabelas()


@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "Aviso": "API de Biblioteca",
        "rotas": ["/autores", "/livros", "/cadastro", "/login", "/perfil"]
    }), 200


@app.route("/status", methods=["GET"])
def verificacao():
    resposta = make_response(jsonify({
        "Aviso": "API em estabilidade",
        "nivel": "online"
    }), 200)

    resposta.headers["APIBiblioteca"] = "Versao4.0"
    return resposta


@app.errorhandler(404)
def erro(erro):
    return jsonify({
        "erro": True,
        "Aviso": "Rota não encontrada",
        "status": 404
    }), 404


@app.errorhandler(400)
def requisicao_invalida(erro):
    return jsonify({"erro": True, "Aviso": "Requisição inválida", "status": 400}), 400


@app.errorhandler(500)
def erro_interno(erro):
    return jsonify({"erro": True, "Aviso": "Erro interno do servidor", "status": 500}), 500


if __name__ == "__main__":
    app.run(debug=True)
