STATUSES = [
    "received",
    "analyzing",
    "pending_docs",
    "approved",
    "finalized",
    "rejected",
]

TRANSITIONS = {
    "received": ["analyzing"],
    "analyzing": ["pending_docs", "approved", "rejected"],
    "pending_docs": ["analyzing", "rejected"],
    "approved": ["finalized"],
    "finalized": [],
    "rejected": [],
}


def is_valid_transition(from_status: str, to_status: str) -> bool:
    return to_status in TRANSITIONS.get(from_status, [])
