from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import (ReadOnlyModelViewSet)
from .models import Notification
from .serializers import (NotificationSerializer)

class NotificationViewSet(ReadOnlyModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = (NotificationSerializer)

    @action(
        detail=True,
        methods=["post"]
    )
    def mark_as_read(
        self,
        request,
        pk=None
    ):

        notification = self.get_object()
        notification.is_read = True
        notification.save()
        return Response(
            {
                "message":
                "Notification marked as read"
            }
        )