from rest_framework import permissions


class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Admin group or superuser can access any task.
    Other users can access only their own tasks.
    """

    def has_object_permission(self, request, view, obj):
        # allow safe methods for admin
        if request.user and (
            request.user.is_superuser
            or request.user.groups.filter(name="Admin").exists()
        ):
            return True
        return obj.owner == request.user
