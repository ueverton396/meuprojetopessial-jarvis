# Meu Projeto Pessoal Jarvis

API independente para gestão de páginas do Facebook com FastAPI, Meta Graph API e Firebase.

## Ambientes e branches

| Ambiente | Branch | Configurações | Publicação |
|---|---|---|---|
| Teste | `develop` | `environments/test/` | Simulada |
| Homologação | `qa` | `environments/qa/` | Simulada até aprovação explícita |
| Produção | `main` | `environments/production/` | Desabilitada até configuração e aprovação |

Fluxo: `feature/*` → `develop` → `qa` → `main`.
Cada promoção deve passar por revisão, testes e aprovação. A implantação e o merge em produção exigem autorização.
A proteção remota das branches e os ambientes de deploy ainda precisam ser configurados no GitHub.
Use projetos Firebase distintos para isolar dados, credenciais e autenticação; nunca compartilhe segredos entre ambientes.
Não duplique o código-fonte por ambiente.

## Roadmap

- MVP: rascunhos, planejamento de publicações e simulação.
- Integração Firebase Admin SDK/Firestore e autenticação.
- Integração oficial Meta Graph API (permissões, página e token aprovados).
- Agendador com processamento idempotente.
- Métricas, comentários e estratégias assistidas por IA.

## Documentação

- [FastAPI](https://fastapi.tiangolo.com/)
- [Graph API](https://developers.facebook.com/docs/graph-api/)
- [Firestore](https://firebase.google.com/docs/firestore)

## Execução local

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export APP_ENV=test
export JARVIS_API_KEY="substitua-por-uma-chave-local"
uvicorn app.main:app --reload
```

Swagger: http://localhost:8000/docs. Coleção Postman em `postman/`.

Testes: `python -m unittest discover -s tests -v`.

Consulte [o guia Meta e Firebase](docs/meta-setup.md). Esta primeira etapa usa rascunhos em memória,
não dispara publicações, não executa agendamentos e não possui conexão Firebase ou Meta ativa.
