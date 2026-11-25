from typing import Any

from rest_framework import permissions
from rest_framework.request import Request
from rest_framework.views import APIView


class IsAuthorOrReadOnly(permissions.BasePermission):
    def has_permission(self, request: Request, view: APIView) -> bool:
        # только аутентицифрованные пользователи могут видеть представления списка
        if request.user.is_authenticated:
            return True

        return False

    def has_object_permission(self, request: Request, view: APIView, obj: Any) -> bool:
        # проверяется разрешение чтение есть для любого запроса по этому мы
        # разрешаем запросы GET HEAD OPTIONS

        if request.method in permissions.SAFE_METHODS:
            return True

        return request.user == obj.author or request.user.is_staff


