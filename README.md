# minha-app-cloud — aluno-7878

API REST stateless em Flask usada nos laboratórios da disciplina de Computação em Nuvem (EmpreendAIoT).

| Lab | Conteúdo |
|---|---|
| Lab 1 | `app.py`: `GET /health` e `PUT /itens/<id>` (400 quando falta o campo `nome`) |
| Lab 2 | `test_app.py` e `.github/workflows/ci.yml` (pytest no GitHub Actions a cada push e pull request) |
| Lab 3 | `Dockerfile` (python:3.11-slim, usuário não root) e `.dockerignore` |

## Rodar

```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python3 app.py            # escuta na porta 8080
pytest -v                 # testes
docker build -t minha-app-cloud:7878-v1 .
docker run -d -p 8080:8080 --name api-7878 minha-app-cloud:7878-v1
```

Sem credenciais no repositório: `.env` e ambientes virtuais estão no `.gitignore`.
