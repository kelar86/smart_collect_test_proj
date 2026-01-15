from celery import shared_task
from django.db import transaction

from api.models import Payout, Status
import time
import logging

logger = logging.getLogger(__name__)

@shared_task(bind=True,
             acks_late=True)
def process_payout(self, payout_id: int):
    try:
        with transaction.atomic():
            payout = Payout.objects.select_for_update().get(id=payout_id)

            if payout.status != Status.CREATED:
                return

            payout.status = Status.PROCESSING
            payout.save(update_fields=["status"])

            # Dummy payout processing
            time.sleep(5)

            payout.status = Status.COMPLETED
            payout.save(update_fields=["status"])

    except Exception as exc:
        logger.exception(f"Payout {payout_id} failed, sending to DLQ")
        raise exc
