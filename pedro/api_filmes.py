api_filmes

from flask import Flask, jsonify

app = Flask(__name__)

filmes = [
    {"id": 1, "nome": "Nosferatu"},
    {"id": 2, "nome": "Velozes e Furiosos"},
    {"id": 3, "nome": "Vingadores: Guerra Infinita"},
]

@app.route("/filmes", methods=["GET"])
def home():
    return jsonify({"mensagem": "API de filmes - Acesse /filmes"})

@app.route("/", methods=["GET"])
def listar_filmes():
    return jsonify(filmes)

if __name__ == "_main_":
    port = int(os.environ.get("PORT",5000))
    app.run(host="0.0.0",port=port)