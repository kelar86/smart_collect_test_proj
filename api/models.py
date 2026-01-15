import uuid

from django.db import models


class Status(models.TextChoices):
    CREATED = 'CREATED', 'Created'
    PROCESSING = 'PROCESSING', 'Processing'
    COMPLETED = 'COMPLETED', 'Completed'
    FAILED = 'FAILED', 'Failed'

class Currency(models.TextChoices):
    USD = "USD", "US Dollar"
    EUR = "EUR", "Euro"
    GBP = "GBP", "British Pound"
    RUB = "RUB", "Russian Rouble"

class PayoutQuerySet(models.QuerySet):
    def alive(self):
        return self.filter(is_deleted=False)

    def delete(self):
        return super().update(is_deleted=True)

    def deleted(self):
        return self.filter(is_deleted=True)

class PayoutManager(models.Manager):
    def get_queryset(self):
        return PayoutQuerySet(self.model, using=self._db).filter(is_deleted=False)

class Payout(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Amount')
    currency = models.CharField(
        max_length=3,
        choices=Currency,
        default=Currency.USD,
        verbose_name="Currency",
    )
    recipient_details = models.TextField(verbose_name='Recipient Details')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Created At')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Updated At')
    description = models.TextField(blank=True, null=True, verbose_name='Description')
    status = models.CharField(
        max_length=20,
        choices=Status,
        default=Status.CREATED
    )
    is_deleted = models.BooleanField(default=False, verbose_name='Is Deleted')
    objects = PayoutManager()
    all_objects = PayoutQuerySet.as_manager()

    def delete(self, using=None, keep_parents=False):
        self.is_deleted = True
        self.save(update_fields=['is_deleted'])
