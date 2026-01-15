import time
import logging

from django.core.management.base import BaseCommand
from kombu import Exchange, Queue, Connection, exceptions

from smart_collect_proj import settings

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

MAX_RETRIES = 10
RETRY_INTERVAL = 5

class Command(BaseCommand):
    help = "Creates DLX and DLQ in RabbitMQ"

    def handle(self, *args, **options):
        broker_url = settings.CELERY_BROKER_URL
        dlx_name = settings.CELERY_DLX
        dlq_name = settings.CELERY_DLQ

        logger.info("Creating DLX/DLQ in RabbitMQ...")

        max_retries = MAX_RETRIES
        retry_interval = RETRY_INTERVAL

        for attempt in range(1, max_retries + 1):
            try:
                with Connection(broker_url) as conn:
                    channel = conn.channel()

                    # Create DLX exchange
                    dlx_exch = Exchange(dlx_name, type="direct", durable=True).bind(channel)
                    dlx_exch.declare()
                    logger.info(f"DLX exchange '{dlx_name}' created")

                    # Create DLQ queue
                    dlq_queue = Queue(
                        dlq_name,
                        exchange=dlx_exch,
                        routing_key=dlq_name,
                        durable=True,
                    ).bind(channel)
                    dlq_queue.declare()
                    logger.info(f"DLQ queue '{dlq_name}' created")

                    logger.info("DLX/DLQ setup complete")
                    return  # success

            except (exceptions.OperationalError, OSError) as e:
                logger.warning(
                    f"Attempt {attempt}/{max_retries}: RabbitMQ not available, retrying in {retry_interval}s... "
                    f"({e})"
                )
                time.sleep(retry_interval)

        logger.error("Failed to create DLX/DLQ after multiple attempts. Check RabbitMQ connection!")
