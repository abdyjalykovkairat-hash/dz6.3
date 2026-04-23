from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    """
    Allows access only to the author of the post for write operations.
    Read-only access for others.
    """
    
    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any request
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Write permissions are only allowed to the author
        return obj.author == request.user


class IsAuthorOrAdmin(permissions.BasePermission):
    """
    Allows access only to the author or admin for specific operations.
    """
    
    def has_object_permission(self, request, view, obj):
        # Allow access if user is author or admin
        return obj.author == request.user or request.user.is_staff


class IsModeratorOrAdmin(permissions.BasePermission):
    """
    Allows access only to moderator or admin.
    In this implementation, we consider staff users as moderators.
    """
    
    def has_permission(self, request, view):
        return request.user.is_staff
