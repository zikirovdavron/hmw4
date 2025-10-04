from rest_framework.permissions import BasePermission
class ProjectPermission(BasePermission):
    def has_permission(self, request, view):
        if request.user.role in ["admin", "manager"]:
            return True
        if request.user.role == "user" and request.method == "GET":
            return True
        return False
    
    def has_object_permission(self, request, view, obj):
        user = request.user
        if user.role == "admin":
            return True
        if user.role == "manager":
            return obj.owner == user  
        if user.role == "user":
            return request.method == "GET"  
        return False

    


class TaskPermission(BasePermission):
    def has_permission(self, request, view):
        if request.user.role in ["admin", "manager"]:
            return True
        if request.user.role == "user" and request.method in ["GET", "POST"]:
            return True
        return False
    
    def has_object_permission(self, request, view, obj):
        user = request.user
        if user.role == "admin":
            return True
        if user.role == "manager":
            return obj.project.owner == user  
        if user.role == "user":
            if request.method in ["PUT","DELETE"]:
                return obj.assignee == user  
            return True  
        return False