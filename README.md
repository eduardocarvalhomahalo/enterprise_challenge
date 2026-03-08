# YOUVISA - Sprint 3

## Visao geral
Nesta sprint, o foco e o acompanhamento do ciclo de vida do processo de visto, com estados bem definidos, comunicacao proativa e explicacoes claras para o cliente.

## Escopo entregue
- Maquina de estados finitos com transicoes validas e historico auditavel.
- API de status com persistencia em SQLite.
- Gatilho de notificacoes em mudancas de estado (event-driven).
- Chatbot com intents basicos e contexto por sessao.
- Governanca para respostas deterministicas e seguras.

## Arquitetura (alto nivel)
1. API recebe eventos internos e atualiza status.
2. FSM valida transicao e grava historico.
3. Gatilho dispara notificacoes e registra log.
4. Chatbot consulta status e explica etapas em linguagem simples.

## Estados do processo
Estados base: received, analyzing, pending_docs, approved, finalized, rejected

Transicoes validas:
- received -> analyzing
- analyzing -> pending_docs, approved, rejected
- pending_docs -> analyzing, rejected
- approved -> finalized

Veja o diagrama em [docs/estado.md](docs/estado.md).

## Endpoints principais
- POST /processes
- GET /processes/{process_id}
- POST /processes/{process_id}/transition
- GET /processes/{process_id}/history
- POST /chatbot
- POST /documents/extract

## Execucao local
1) Instale dependencias:

```
pip install -r requirements.txt
```

2) Execute a API:

```
uvicorn youvisa.main:app --reload
```

3) Abra a interface:

```
http://127.0.0.1:8000
```

## Guia para video
Use o roteiro em [docs/guia_video.md](docs/guia_video.md).

## Governanca de IA
- Respostas sao baseadas em templates aprovados.
- Proibido inferir prazos, aprovacoes finais ou decisao institucional.
- Mensagens devem ser claras e sem promessas.

## Observacoes
Fazendo mensal a Eduardo Carvalho RM559438 e Jhonatan Salles 554190.

Este repositorio contem uma base funcional minima para demonstracao. Integre um provedor real de mensageria e IA generativa na sua infraestrutura quando necessario.
