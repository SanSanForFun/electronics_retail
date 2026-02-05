from rest_framework.permissions import BasePermission


class IsActiveUser(BasePermission):
    """Разрешает доступ только активным сотрудникам"""
    message = 'Доступ к API разрешен только активным сотрудникам.'

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return request.user.is_active
