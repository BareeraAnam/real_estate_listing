from rest_framework.routers import DefaultRouter
from .views import AgentViewSet

router = DefaultRouter()
router.register( "",AgentViewSet, basename="agents")
urlpatterns = router.urls