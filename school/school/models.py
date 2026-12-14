
import uuid
from django.db import models
from django.contrib.auth.models import User


class Base(models.Model):

    reference_id = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True
    )

    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+"
    )

    updated_at = models.DateTimeField(auto_now=True)

    deleted_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+"
    )

    deleted_at = models.DateTimeField(
        null=True,
        blank=True
    )

    is_delete = models.BooleanField(default=False)

    class Meta:
        abstract = True
