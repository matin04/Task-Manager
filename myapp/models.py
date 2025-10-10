from django.db import models

class User(models.Model):
    username = models.CharField( max_length=150)
    email = models.EmailField( max_length=254)
    password_hash = models.CharField( max_length=250)
    created_at = models.DateTimeField( auto_now_add=True)
    updated_at = models.DateTimeField( auto_now=True)
    is_active = models.BooleanField( default=True)
    is_deleted = models.BooleanField( default=False)

    def __str__(self):
        return self.username


class Roles(models.Model):
    ROLE_CHOICES = [('owner', 'Owner'), ('admin', 'Admin'), ('member', 'Member')]
    name = models.CharField( max_length=150, unique=True, choices=ROLE_CHOICES, default='member')
    description = models.TextField()
    
    def __str__(self):
        return self.name


class Permissions(models.Model):
    PERMISSION_CHOICES = [('create_task', 'Create_task'),('delete_team', 'Delete_team')]
    name = models.CharField( max_length=150, unique=True, choices=PERMISSION_CHOICES, default='create_task')
    description = models.TextField()
    
    def __str__(self):
        return self.name


class Role_permissions(models.Model):
    roles = models.ForeignKey(Roles, on_delete=models.CASCADE, related_name='role_permission')
    permission = models.ForeignKey(Permissions, on_delete=models.CASCADE, related_name='permission_role')
    
    def __str__(self):
        return f"{self.roles.name} - {self.permission.name}"



class Team(models.Model):
    name = models.CharField( max_length=150)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='owned_teams')
    created_at = models.DateTimeField( auto_now_add=True)
    updated_at = models.DateTimeField( auto_now=True)

    def __str__(self):
        return self.name


class Task(models.Model):
    team_id = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField( max_length=250)
    description = models.TextField()
    deadline = models.DateTimeField()
    status = models.CharField( max_length=50)
    author_id = models.ForeignKey(User, on_delete=models.CASCADE, related_name='authored_tasks')
    assignee_id = models.ForeignKey(User, on_delete=models.CASCADE, related_name='assigned_tasks')
    parent_task_id = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField( auto_now_add=True)
    updated_at = models.DateTimeField( auto_now=True)
    completed_at = models.DateTimeField( null=True, blank=True)
    is_deleted = models.BooleanField( default=False)
    

    def __str__(self):
        return self.title


class Comment(models.Model):
    task_id = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='comments')
    author_id = models.ForeignKey(User, on_delete=models.CASCADE, related_name='authored_comments')
    text = models.TextField()
    created_at = models.DateTimeField( auto_now_add=True)
    updated_at = models.DateTimeField( auto_now=True)
    is_deleted = models.BooleanField( default=False)


    def __str__(self):
        return f"Comment by {self.author_id} on {self.task_id}"



class Team_membership(models.Model):
    STATUS_CHOICES = [('pending', 'Pending'), ('accepted','Accepted')]
    user_id = models.ForeignKey(User, on_delete=models.CASCADE,  related_name='team_memberships')
    team_id = models.ForeignKey(Team, on_delete=models.CASCADE)
    role_id = models.ForeignKey(Roles, on_delete=models.CASCADE)
    status = models.CharField( max_length=50, choices=STATUS_CHOICES, default='pending')
    invited_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='invitations_sent')
    invited_at = models.DateTimeField( auto_now_add=True)
    joined_at = models.DateTimeField( auto_now_add=True)
    left_at = models.DateTimeField( auto_now_add=True)
    
    def __str__(self):
        return self.user_id.username


class Activity_logs(models.Model):
    ACTION_CHOICES = [('create', 'Create'), ('update', 'Update'), ('delete', 'Delete')]
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)
    entity_type = models.CharField( max_length=50)
    entity_id = models.IntegerField()
    action = models.CharField( max_length=50, choices=ACTION_CHOICES)
    changes = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField( auto_now_add=True)
    
    def __str__(self):
        return self.user_id.username