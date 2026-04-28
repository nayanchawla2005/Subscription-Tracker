from django import forms
from .models import Subscription

class SubscriptionForm(forms.ModelForm):
    class Meta:
        model = Subscription
        fields = ['name', 'cost', 'billing_cycle', 'start_date', 'next_billing_date']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'next_billing_date': forms.DateInput(attrs={'type': 'date'}),
        }