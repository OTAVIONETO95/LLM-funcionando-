
from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://ollama:11434")
MODEL = "llama3.2:1b"

@app.route("/")
def home():
    return "Laboratorio de Seguranca de Aplicacoes com LLM funcionando!"

@app.route("/perguntar", methods=["POST"])
def perguntar():
    dados = request.get_json()

    pergunta = dados.get("pergunta", "")

    if not pergunta:
        return jsonify({"erro": "Informe uma pergunta"}), 400

    resposta = requests.post(
        f"{OLLAMA_HOST}/api/generate",
        json={
            "model": MODEL,
            "prompt": pergunta,
            "stream": False
        },
        timeout=180
    )

    resultado = resposta.json()

    return jsonify({
        "pergunta": pergunta,
        "resposta": resultado.get("response", "")
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
