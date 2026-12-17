from flask import Flask, request, jsonify

app = Flask(__name__)
ALUNO_ID = "aluno-2274"

# Armazenamento simulado em memória apenas para o exercício do Lab 1
DISPOSITIVOS = {
    f"dev-{ALUNO_ID}-01": {"nome": "Sensor Sala 01", "status": "ativo"}
}

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "servico": f"api-rest-{ALUNO_ID}"
    }), 200

@app.route("/dispositivos/<device_id>", methods=["PUT"])
def atualizar_dispositivo(device_id):
    dados = request.get_json(silent=True)
    if not dados or "nome" not in dados or not str(dados["nome"]).strip():
        return jsonify({
            "erro": "Campo obrigatorio 'nome' ausente ou vazio.",
            "servico": f"api-rest-{ALUNO_ID}"
        }), 400

    DISPOSITIVOS[device_id] = {
        "nome": str(dados["nome"]).strip(),
        "status": dados.get("status", "ativo")
    }
    return jsonify({
        "device_id": device_id,
        "dados": DISPOSITIVOS[device_id],
        "servico": f"api-rest-{ALUNO_ID}"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
