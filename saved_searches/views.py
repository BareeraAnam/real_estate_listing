from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated  
from .models import SavedSearch
from .serializers import SavedSearchSerializer

class SavedSearchViewSet(ModelViewSet):
    serializer_class = SavedSearchSerializer
    permission_classes = [IsAuthenticated]  

    def get_queryset(self):
        
        if self.request.user.is_staff:
            return SavedSearch.objects.all()
        return SavedSearch.objects.filter(user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)