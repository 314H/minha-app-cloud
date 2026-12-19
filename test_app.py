from app import app

# Regra de autenticidade: aluno_id com os 4 ultimos digitos da matricula
ALUNO_ESPERADO = "aluno-0000"  # falha proposital: valor do modelo da apostila


def test_health_endpoint():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"
    assert resp.get_json()["aluno_id"] == ALUNO_ESPERADO


def test_put_sem_nome_retorna_400():
    client = app.test_client()
    resp = client.put("/itens/1", json={"descricao": "Sensor-7878"})
    assert resp.status_code == 400


def test_put_valido_retorna_200():
    client = app.test_client()
    resp = client.put("/itens/1", json={"nome": "Sensor-A-7878"})
    assert resp.status_code == 200
    assert resp.get_json() == {"id": "1", "nome": "Sensor-A-7878"}
