from . import db


def dispatch_status_change(process_id: str, to_status: str) -> None:
    # Placeholder for real email/SMS/WhatsApp integration.
    message = f"Status atualizado para: {to_status}."
    db.add_notification(process_id, "email", message)
