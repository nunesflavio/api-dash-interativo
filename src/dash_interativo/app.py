from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

base_dados = []

@app.route("/leitura",methods=["POST"])
def recebe_leituras():
    dados =request.json
    base_dados.append(dados)

    print("Dados recebidos!", dados)

    return jsonify({"mensagem": "dados recebidos"})

@app.route("/listar", methods=["GET"])
def visualizacao():

    return jsonify(base_dados)

if __name__ == "__main__":
    app.run("0.0.0.0", port=5000)
