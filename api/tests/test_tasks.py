from unittest.mock import patch

import pytest

from api.services.payout_services import create_payout

@pytest.mark.django_db(transaction=True)
def test_create_payout_schedules_celery_task_after_commit():
    with patch(
        "api.tasks.payout_tasks.process_payout.apply_async"
    ) as mock_apply:
        payout = create_payout(
            amount=50,
            currency="EUR",
            recipient_details="Alice",
        )

    mock_apply.assert_called_once_with((payout.id,), retry=False)
