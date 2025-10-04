from django.urls import path
from .views import ProjectListCreateView, TaskListCreateView, ProjectListCreateView, ProjectRetrieveView, ProjectUpdateView, ProjectDeleteView,TaskListCreateView, TaskRetrieveView, TaskUpdateView, LogoutView,RegisterView,TaskDeleteView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
urlpatterns = [
    path('register/', RegisterView.as_view()),               
    path('login/', TokenObtainPairView.as_view()),  
    path('token/refresh/', TokenRefreshView.as_view()),  
    path('logout/', LogoutView.as_view()),    
    path('projects/', ProjectListCreateView.as_view()),
    path('projects/<int:pk>/', ProjectRetrieveView.as_view()),
    path('projects_update<int:pk>/', ProjectUpdateView.as_view()),
    path('projects_delete/<int:pk>/', ProjectDeleteView.as_view()),
    path('tasks/', TaskListCreateView.as_view()),
    path('tasks/<int:pk>/', TaskRetrieveView.as_view()),
    path('tasks_update/<int:pk>/', TaskUpdateView.as_view()),
    path('tasks_delete/<int:pk>/', TaskDeleteView.as_view()),
]