import uuid
from decimal import Decimal

from django.db import models
from django.contrib.auth.models import User


def generate_tracking_number():
    return uuid.uuid4().hex[:12].upper()


class Parcel(models.Model):
    STATUS_CHOICES = [
        ('created', 'Created'),
        ('accepted', 'Accepted'),
        ('in_transit', 'In transit'),
        ('out_for_delivery', 'Out for delivery'),
        ('delivered', 'Delivered'),
        ('canceled', 'Canceled'),
    ]

    sender = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='sent_parcels'
    )

    receiver_name = models.CharField(max_length=255)
    receiver_address = models.CharField(max_length=500)
    receiver_phone = models.CharField(max_length=20, blank=True)

    weight_kg = models.DecimalField(max_digits=5, decimal_places=2)
    price = models.DecimalField(max_digits=8, decimal_places=2)

    tracking_number = models.CharField(
        max_length=20,
        unique=True,
        default=generate_tracking_number,
        editable=False,
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='created',
    )

    assigned_to = models.ForeignKey(
        User,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='assigned_parcels',
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.tracking_number} - {self.get_status_display()}"

    def calculate_price(self):
        base = Decimal('20.00')
        per_kg = Decimal('10.00')
        return base + per_kg * self.weight_kg


class ParcelStatusHistory(models.Model):
    parcel = models.ForeignKey(
        Parcel, on_delete=models.CASCADE, related_name='status_history'
    )
    old_status = models.CharField(max_length=20)
    new_status = models.CharField(max_length=20)
    changed_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True
    )
    changed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (
            f"{self.parcel.tracking_number}: "
            f"{self.old_status} → {self.new_status}"
        )
