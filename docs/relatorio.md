# Relatorio tecnico (Sprint 3)

## Decisoes de arquitetura
- API em FastAPI para simplicidade e velocidade de entrega.
- Persistencia em SQLite para rastreabilidade e historico auditavel.
- FSM explicita para controlar transicoes validas.
- Notificacoes event-driven a partir de mudancas de estado.

## Logica de status
- Cada processo possui um estado atual e historico de transicoes.
- Eventos internos disparam transicao, validacao e log.
- O sistema impede transicoes invalidas para evitar inconsistencias.

## Notificacoes
- Um evento de mudanca gera notificacoes com canal e mensagem.
- O historico de notificacoes fica registrado para auditoria.

## Governanca de IA
- Mensagens sao deterministicas e nao inferem prazos ou aprovacao final.
- Respostas sao limitadas ao estado atual e proximos passos genericos.

## Chatbot
- Classificacao simples de intents (status, documentos, proximos passos).
- Contexto de sessao para evitar respostas desconexas.

## Proximos passos
- Integrar fila de eventos (ex: RabbitMQ, SQS).
- Integrar provedor real de email/SMS/WhatsApp.
- Substituir regras por LLM com guard rails robustos.
