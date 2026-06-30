from django.shortcuts import render

# Create your views here.
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Agent
from .serializers import AgentSerializer

class AgentViewSet(ModelViewSet):
    queryset = Agent.objects.all()
    serializer_class = AgentSerializer

    @action(
        detail=True,
        methods=["get"]
    )
    def properties(
        self,
        request,
        pk=None
    ):

        agent = self.get_object()

        return Response(
            {
                "agent": agent.agency_name,
                "message": "Agent Properties"
            }
        )