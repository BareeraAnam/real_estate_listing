from rest_framework.permissions import BasePermission


class IsAgentOwner(BasePermission):

    def has_object_permission(
        self,
        request,
        view,
        obj
    ):
        return obj.user == request.userfrom rest_framework.permissions import BasePermission


class IsAgentOwner(BasePermission):

    def has_object_permission(
        self,
        request,
        view,
        obj
    ):
        return obj.user == request.user