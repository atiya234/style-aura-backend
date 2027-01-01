from rest_framework.permissions import BasePermission
from rest_framework.permissions import SAFE_METHODS



class IsAdminOrReadOnly(BasePermission):

    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if request.method in SAFE_METHODS:
            return True
        if not request.user.is_staff:
            return False
        else:
            return True





        

        