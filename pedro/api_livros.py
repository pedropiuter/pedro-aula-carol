from flask import Flask, jsonify

app = Flask(__name__)

livros = [
    {"id": 1, "nome": "Biblia Sagrada"},
    {"id": 2, "nome": "Jogos Vorazes"},
    {"id": 3, "nome": "Diario de Um Banana: Dias de Cão"},
]

@app.route("/livros", methods=["GET"])
def home():
    return jsonify({"mensagem": "API de livros - Acesse /livros"})

@app.route("/", methods=["GET"])
def listar_livros():
    return jsonify(livros)

if __name__ == "_main_":
    port = int(os.environ.get("PORT",5000))
    app.run(host="0.0.0",port=port)


