SAFE_MESSAGES = {
    "received": "Recebemos sua solicitacao e iniciaremos a analise em breve.",
    "analyzing": "Seu processo esta em analise. Assim que houver atualizacao, vamos avisar.",
    "pending_docs": "Seu processo precisa de documentos adicionais. Envie os itens solicitados.",
    "approved": "Seu processo foi aprovado e esta na etapa final de conclusao.",
    "finalized": "Seu processo foi finalizado. Se precisar de algo, estamos a disposicao.",
    "rejected": "Seu processo foi encerrado. Para detalhes, fale com o atendimento.",
}


FORBIDDEN_KEYWORDS = [
    "prazo",
    "dias",
    "semanas",
    "aprovacao garantida",
    "decisao final",
]


def explain_status(status: str) -> str:
    return SAFE_MESSAGES.get(status, "Nao foi possivel identificar o status no momento.")


def enforce_guardrails(message: str) -> str:
    lowered = message.lower()
    for word in FORBIDDEN_KEYWORDS:
        if word in lowered:
            return "Nao posso informar prazos ou decisoes finais."
    return message
