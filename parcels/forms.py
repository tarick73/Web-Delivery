from django import forms
from .models import Parcel


class ParcelCreateForm(forms.ModelForm):
    class Meta:
        model = Parcel
        fields = [
            'receiver_name',
            'receiver_address',
            'receiver_phone',
            'weight_kg',
        ]


class ParcelStatusUpdateForm(forms.ModelForm):
    class Meta:
        model = Parcel
        fields = ['status']
