from flask import Flask, jsonify

app = Flask(__name__)

jogos = [
    {"id": 1, "nome": "The Last of Us Part II"},
    {"id": 2, "nome": "Minecraft II"},
    {"id": 3, "nome": "Fortnite II"},
]

@app.route("/jogos", methods=["GET"])
def home():
    return jsonify({"mensagem": "API de jogos - Acesse /jogos"})

@app.route("/", methods=["GET"])
def listar_jogos():
    return jsonify(jogos)

if __name__ == "_main_":
    port = int(os.environ.get("PORT",5000))
    app.run(host="0.0.0",port=port)
 