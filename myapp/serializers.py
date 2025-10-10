from rest_framework import serializers
from .models import *
from django.contrib.auth.hashers import make_password, check_password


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
    class Meta:
        model = Role_permissions
        fields = ['roles', 'permission', 'role_name', 'permission_name'] 


class TeamSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source = 'owner.username', read_only = True)
    class Meta:
        
        model = Team
        fields = ['name','owner','owner_name','created_at','updated_at']
    

class TaskSerializer(serializers.ModelSerializer):
    team_name = serializers.CharField(source = 'team_id.name', read_only = True)
    author_name = serializers.CharField(source = 'author_id', read_only = True)
    assignee_name = serializers.CharField(source = 'assignee_id', read_only = True)
    
    class Meta:
        model = Task
        fields = ['team_id', 'team_name', 'title', 'description', 'deadline', 'status', 'author_id', 'author_name', 'assignee_id', 'assignee_name', 'parent_task_id', 'created_at','updated_at', 'completed_at', 'is_deleted']
        
    

class CommentSerializer(serializers.ModelSerializer):
    task_name= serializers.CharField(source = 'task_id', read_only = True)
    author_name= serializers.CharField(source = 'author_id', read_only = True)
    class Meta:
        model = Comment
        fields = ['task_id', 'task_name', 'author_id','author_name', 'text', 'created_at', 'is_deleted']
    

class TeamMembershipSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source = 'user_id',read_only = True)
    team_name = serializers.CharField(source = 'team_id',read_only = True)
    role_name = serializers.CharField(source = 'role_id',read_only = True)
    invited_name = serializers.CharField(source = 'invited_by.username',read_only = True)
    class Meta:
        model = Team_membership
        fields = ['user_id', 'user_name', 'team_id', 'team_name', 'role_id', 'role_name', 'status', 'invited_by','invited_name', 'invited_at', 'joined_at', 'left_at']
    

class ActivityLogSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source = 'user_id', read_only = True)
    class Meta:
        model = Activity_logs
        fields = ['user_id', 'user_name', 'entity_type', 'entity_id','action', 'changes', 'created_at']



class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True, required = True)
    
    class Meta:
        model= User
        fields = ['username', 'email', 'password']
    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.password_hash = make_password(password)
        user.save()
        return user

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only = True)
    def validate(self, data):
        from .models import User
        email = data.get('email')
        password = data.get('password')
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError("Это email нет в системе")
        if not check_password(password, user.password_hash):
            raise serializers.ValidationError("Парол неверный")
        if not user.is_active:
            raise serializers.ValidationError("Аккаунт неактивен")
        data['user'] = user
        return data