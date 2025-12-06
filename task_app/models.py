from django.db import models
from datetime import date

import uuid

class Task(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4
    )

    name = models.CharField(max_length=255)
    deadline = models.DateField(default=date.today)
    created_at = models.DateField(auto_now_add=True)
    description = models.TextField(null=True)

    class Meta:
        db_table="drf_tasks"


