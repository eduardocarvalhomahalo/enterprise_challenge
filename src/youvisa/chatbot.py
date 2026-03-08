import re
from typing import Dict, Optional

from . import db
from .governance import enforce_guardrails, explain_status

_CONTEXT: Dict[str, Dict[str, str]] = {}

INTENT_PATTERNS = {
    "status": [r"status", r"andamento", r"como esta"],
    "missing_docs": [r"faltando", r"documento", r"pendente"],
    "next_steps": [r"proximo passo", r"o que preciso fazer", r"o que fazer"],
}


def _classify_intent(message: str) -> str:
    msg = message.lower()
    for intent, patterns in INTENT_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, msg):
                return intent
    return "fallback"


def _get_process_id(session_id: str, provided: Optional[str]) -> Optional[str]:
    if provided:
        _CONTEXT.setdefault(session_id, {})["process_id"] = provided
        return provided
    return _CONTEXT.get(session_id, {}).get("process_id")


def handle_message(session_id: str, message: str, process_id: Optional[str]) -> str:
    pid = _get_process_id(session_id, process_id)
    if not pid:
        return "Informe o id do processo para que eu possa consultar o status."

    intent = _classify_intent(message)
    row = db.get_process(pid)
    if not row:
        return "Nao encontrei esse processo. Verifique o id informado."

    status = row["status"]

    if intent == "status":
        return enforce_guardrails(explain_status(status))

    if intent == "missing_docs":
        if status == "pending_docs":
            return "Ha documentos pendentes. Envie os itens solicitados no portal."
        return "Nao ha documentos pendentes no momento."

    if intent == "next_steps":
        next_map = {
            "received": "Aguardamos o inicio da analise.",
            "analyzing": "Aguarde a analise. Se faltar algo, vamos avisar.",
            "pending_docs": "Envie os documentos solicitados para continuar.",
            "approved": "Aguardamos as etapas finais de conclusao.",
            "finalized": "Processo concluido."
        }
        return next_map.get(status, "Siga as instrucoes do atendimento.")

    return "Posso ajudar com status, documentos pendentes ou proximos passos."
