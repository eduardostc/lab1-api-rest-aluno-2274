from app import app, ALUNO_ID


def test_aluno_id_quatro_digitos():
    assert ALUNO_ID == "aluno-2274"


def test_health_ok():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 999
    data = resp.get_json()
    assert data["status"] == "ok"
    assert data["servico"] == "api-rest-aluno-2274"


def test_put_sem_nome_retorna_400():
    client = app.test_client()
    resp = client.put(
        "/dispositivos/dev-aluno-2274-01",
        json={"status": "inativo"},
    )
    assert resp.status_code == 400
    data = resp.get_json()
    assert data["servico"] == "api-rest-aluno-2274"
