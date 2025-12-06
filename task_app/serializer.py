from rest_framework import serializers
from datetime import date

from .models import Task

class TaskSerializer (serializers.Serializer):
    taskId = serializers.UUIDField(
        source = 'id',
        read_only = True, 
    )
    name = serializers.CharField(max_length = 255)
    description = serializers.CharField(required=False)
    deadline = serializers.DateField(default=date.today)
    created_at = serializers.DateField(read_only=True)
    days_left = serializers.SerializerMethodField()

    def get_days_left(self, instance:Task):
        today = date.today()
        days_left = (instance.deadline - today).days
        return max (days_left, 0)

    def create(self, validated_data):
        return Task.objects.create(**validated_data)


    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.description = validated_data.get('description', instance.description)
        instance.deadline = validated_data.get('deadline', instance.deadline)
        instance.save()
        return instance

