from rest_framework.permissions import BasePermission

class IsCustomer(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'customer'

class IsAgent(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'agent'

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'admin'
