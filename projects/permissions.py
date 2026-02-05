from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission):
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'ADMIN'

class IsAdminOrManager(BasePermission):
  
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role in ['ADMIN', 'MANAGER']

class IsAdminOrAssignedManager(BasePermission):
   
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.user.role == 'ADMIN':
            return True
        if request.user.role == 'MANAGER' and obj.user_assigned == request.user:
            return True
        return False

class IsAdminOrAssignedManagerOrAssignedUser(BasePermission):
   
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.user.role == 'ADMIN':
            return True
        if request.user.role == 'MANAGER' and obj.user_assigned == request.user:
            return True
        if request.user.role == 'USER':
            return obj.tasks.filter(user_assigned=request.user).exists()
        return False
