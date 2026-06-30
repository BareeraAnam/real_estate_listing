from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsPropertyOwner(BasePermission):
    """ Sirf property ka apna agent hi usse update ya delete kar sake """
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        
        return obj.agent.user == request.user