import pytest

from api.models import Payout, Currency


@pytest.mark.django_db
def test_soft_delete_instance():
    payout = Payout.objects.create(
        amount=20,
        currency=Currency.GBP,
        recipient_details="Charlie"
    )

    payout.delete()
    payout.refresh_from_db()
    assert payout.is_deleted is True
    assert Payout.objects.filter(id=payout.id).count() == 0
    assert Payout.all_objects.filter(id=payout.id).count() == 1



@pytest.mark.django_db
def test_soft_delete_queryset():
    p1 = Payout.objects.create(amount=10, currency=Currency.USD, recipient_details="A")
    p2 = Payout.objects.create(amount=15, currency=Currency.EUR, recipient_details="B")

    Payout.all_objects.filter(id=p1.id).delete()

    p1.refresh_from_db()
    assert p1.is_deleted is True
    assert Payout.objects.filter(id=p1.id).count() == 0
    assert Payout.objects.filter(id=p2.id).count() == 1