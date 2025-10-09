from rest_framework import serializers
from .models import *

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'
        

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model= Roles
        fields = '__all__'


class PermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permissions
        fields = '__all__'


class RolePermissionSerializer(serializers.ModelSerializer):
    role_name = serializers.CharField(source = 'roles.name', read_only = True)
    permission_name = serializers.CharField(source = 'permission.name', read_only = True)
    class Model:
        model = Role_permissions
        fields = ['roles', 'permission', 'role_name', 'permission_name'] 


class TeamSerializer(serializers.Serializer):
    owner_name = serializers.CharField(sourse = 'owner.name', read_only = True)
    class Meta:
        
        model = Team
        fields = ['name','owner','owner_name','create_at','update_at']
    

class TaskSerializer(serializers.Serializer):
    time_name = serializers.CharField(source = 'time_id', read_only = True)
    author_name = serializers.CharField(source = 'author_id', read_only = True)
    assignee_name = serializers.CharField(source = 'assignee_id', read_only = True)
    
    class Meta:
        model = Task
        fields = ['team_id', 'time_name', 'title', 'description', 'deadline', 'status', 'author_id', 'author_name', 'assignee_id', 'assignee_name', 'parent_task_id', 'create_at','update_at', 'completed_at', 'is_deleted']
        
    

class CommentSerializer(serializers.Serializer):
    task_name= serializers.CharField(source = 'task_id', read_only = True)
    author_name= serializers.CharField(source = 'author_id', read_only = True)
    class Meta:
        model = Comment
        fields = ['task_id', 'task_name', 'author_id','author_name', 'text', 'created_at', 'is_deleted']
    

class TeamMembershipSerializer(serializers.Serializer):
    user_name = serializers.CharField(source = 'user_id',read_only = True)
    team_name = serializers.CharField(source = 'team_id',read_only = True)
    role_name = serializers.CharField(source = 'role_id',read_only = True)
    invited_name = serializers.CharField(source = 'invited_id',read_only = True)
    class Meta:
        model = Team_membership
        fields = ['user_id', 'user_name', 'team_id', 'team_name', 'role_id', 'role_name', 'status', 'invited_by','invited_name', 'invited_at', 'joined_at', 'left_at']
    

class ActivityLogSerializer(serializers.Serializer):
    user_name = serializers.CharField(source = 'user_id', read_line = True)
    class Meta:
        model = Activity_logs
        fields = ['user_id', 'user_name', 'entity_type', 'entity_id','action', 'changes', 'created_at']