from decimal import Decimal

import pytest

from api.models import Payout, Status
from api.services.payout_services import (
    create_payout,
    update_payout_status,
)


@pytest.mark.django_db
def test_create_payout_success():
    payout = create_payout(
        amount=100,
        currency="USD",
        recipient_details="John Doe",
        description="Test payout",
    )

    assert Payout.objects.count() == 1
    assert payout.amount == Decimal("100")
    assert payout.currency == "USD"
    assert payout.status == Status.CREATED


@pytest.mark.django_db
def test_create_payout_invalid_amount():
    with pytest.raises(ValueError, match="Amount must be positive"):
        create_payout(
            amount=0,
            currency="USD",
            recipient_details="John Doe",
        )


@pytest.mark.django_db
def test_update_payout_status_success():
    payout = Payout.objects.create(
        amount=100,
        currency="USD",
        recipient_details="Bob",
        status=Status.CREATED,
    )

    updated = update_payout_status(payout.id, Status.PROCESSING)

    payout.refresh_from_db()
    assert updated.status == Status.PROCESSING

@pytest.mark.django_db
def test_update_payout_status_not_found():
    with pytest.raises(ValueError, match="Payout not found"):
        update_payout_status(payout_id=9999, status=Status.PROCESSING)

@pytest.mark.django_db
def test_update_payout_status_invalid_status():
    payout = Payout.objects.create(
        amount=100,
        currency="USD",
        recipient_details="Bob",
        status=Status.CREATED,
    )

    with pytest.raises(ValueError, match="Invalid status"):
        update_payout_status(payout.id, "WRONG_STATUS")