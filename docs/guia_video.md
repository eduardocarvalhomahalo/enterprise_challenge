# Guia de uso e roteiro do video

## Objetivo
Mostrar consulta de status, atualizacao automatica, notificacao registrada, chatbot e extracao de documento.

## O que e cada caixa da interface

### 1. Criar processo
Funcao: cria um novo processo com um `process_id` e status inicial `received`.
Quando usar: no inicio da demo para gerar um ID valido.
Saida esperada: JSON com `process_id` e `status`.

### 2. Consultar status
Funcao: consulta status atual e historico de transicoes do processo.
Quando usar: depois de criar o processo e apos cada transicao.
Saida esperada: badge de status, etapas destacadas e linha do tempo.

### 3. Transicao de status
Funcao: simula eventos internos do pipeline que mudam o estado do processo.
Quando usar: para demonstrar o fluxo da FSM (ex: received -> analyzing).
Saida esperada: JSON com `from_status` e `to_status`.

### 4. Chatbot
Funcao: responde perguntas de status, documentos pendentes e proximos passos.
Quando usar: apos alterar o status para mostrar mensagens claras ao cliente.
Saida esperada: resposta textual baseada no status atual.

### 5. Extrair documento
Funcao: extrai campos padronizados de um texto e aponta faltantes.
Quando usar: para mostrar leitura automatica e validacoes basicas.
Saida esperada: lista de campos extraidos, faltantes e possiveis inconsistencias.

## Preparacao
1) Instale dependencias:

```
pip install -r requirements.txt
```

2) Inicie a API:

```
uvicorn youvisa.main:app --reload --app-dir src
```

3) Abra no navegador:

```
http://127.0.0.1:8000
```

## Roteiro sugerido (3-4 minutos)
1) Criar processo
- Clique em "Criar processo".
- Mostre o `process_id` gerado e diga que e o identificador do cliente.

2) Consultar status
- Clique em "Consultar".
- Mostre status inicial `received` e a linha do tempo vazia.

3) Atualizar status
- Em "Transicao de status", preencha:
	- to_status: `analyzing`
	- event: `start_analysis`
- Clique em "Atualizar status" e depois "Consultar".
- Mostre a etapa `analyzing` ativa.

4) Simular documentos pendentes
- Atualize para `pending_docs` com evento `missing_docs`.
- Consulte novamente e destaque a etapa e a linha do tempo.

5) Chatbot
- Pergunte: "qual o status do meu processo?"
- Pergunte: "esta faltando algum documento?"
- Mostre que a resposta muda conforme o status.

6) Extracao de documento
- Cole o texto padronizado e clique em "Extrair".
- Mostre os campos extraidos e os faltantes.

7) Encerramento
- Diga que as transicoes sao auditaveis e notificacoes sao registradas no banco.

## Texto padronizado para teste
```
Nome: Ana Silva
Passaporte: AB123456
Data de nascimento: 12/03/1990
Nacionalidade: Brasileira
Email: ana@email.com
```
