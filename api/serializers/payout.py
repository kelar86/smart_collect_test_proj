from decimal import Decimal

from rest_framework import serializers
from api.models import Payout, Status


class PayoutSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payout
        read_only_fields = ("id", "created_at", "updated_at")
        exclude = ("is_deleted",)

    def validate_amount(self, value): # noqa: N805
        if value <= 0:
            raise serializers.ValidationError("Amount must be positive")
        return value

class PayoutUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Payout
        fields = ("status",)

    def validate_status(self, value): # noqa: N805
        if value not in Status.values:
            raise serializers.ValidationError("Invalid status")
        return value


class PayoutCreateSerializer(serializers.ModelSerializer):
    amount = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        min_value=Decimal("0.01"),
    )
    class Meta:
        model = Payout
        exclude = ("id", "status", "is_deleted", "created_at", "updated_at")


