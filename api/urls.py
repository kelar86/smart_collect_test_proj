from rest_framework.routers import DefaultRouter

from api.views.payout import PayoutViewSet

router = DefaultRouter()
router.register(r"payouts", PayoutViewSet, basename="payout")

urlpatterns = router.urls
