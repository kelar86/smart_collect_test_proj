from django.db import transaction

from api.models import Payout, Status
from api.tasks.payout_tasks import process_payout

def create_payout(amount: float, currency: str, recipient_details: str, description: str = None) -> Payout:
    if amount <= 0:
        raise ValueError("Amount must be positive")

    with transaction.atomic():
        payout = Payout.objects.create(
            amount=amount,
            currency=currency,
            recipient_details=recipient_details,
            description=description,
            status=Status.CREATED,
        )
        transaction.on_commit(lambda: process_payout.apply_async((payout.id,), retry=False))
    return payout


def update_payout_status(payout_id: int, status: str) -> Payout:
    payout = Payout.objects.filter(id=payout_id).first()
    if not payout:
        raise ValueError("Payout not found")

    if status not in Status.values:
        raise ValueError("Invalid status")

    payout.status = status
    payout.save(update_fields=["status"])
    return payout
