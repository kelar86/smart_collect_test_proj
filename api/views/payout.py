from drf_spectacular.utils import extend_schema
from rest_framework import viewsets, status
from rest_framework.response import Response

from api.models import Payout
from api.serializers.payout import PayoutSerializer, PayoutUpdateSerializer, PayoutCreateSerializer
from api.services.payout_services import create_payout, update_payout_status


@extend_schema(summary="Payout")
class PayoutViewSet(viewsets.ModelViewSet):
    queryset = Payout.objects.all()
    http_method_names = ["get", "post", "patch", "delete", "head", "options"]

    def get_serializer_class(self):
        if self.action == "create":
            return PayoutCreateSerializer
        if self.action in ("partial_update", "update"):
            return PayoutUpdateSerializer
        return PayoutSerializer

    def create(self, request, *args, **kwargs):
        serializer = PayoutCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        payout = create_payout(
            amount=serializer.validated_data["amount"],
            currency=serializer.validated_data["currency"],
            recipient_details=serializer.validated_data["recipient_details"],
            description=serializer.validated_data.get("description"),
        )

        return Response(PayoutSerializer(payout).data, status=status.HTTP_201_CREATED)

    def partial_update(self, request, *args, pk=None, **kwargs):
        serializer = PayoutUpdateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)

        try:
            payout = update_payout_status(
                payout_id=pk,
                status=serializer.validated_data["status"]
            )
        except ValueError as e:
            return Response({"detail": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        return Response(PayoutSerializer(payout).data)
