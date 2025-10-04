from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Project,Task


User = get_user_model()
class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('username', 'password', 'role')
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
        )
        return user

class ProjectSerializer(serializers.ModelSerializer):
    owner = RegisterSerializer(read_only = True)
    class Meta:
        model = Project
        fields = ['name','owner']

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = "__all__"
        read_only_fields = ('assignee',)