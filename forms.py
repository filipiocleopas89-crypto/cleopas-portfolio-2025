from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["naran", "email", "assuntu", "mensajen"]
        widgets = {
            "naran": forms.TextInput(attrs={"placeholder": "Hakerek ita-nia naran"}),
            "email": forms.EmailInput(attrs={"placeholder": "email@example.com"}),
            "assuntu": forms.TextInput(attrs={"placeholder": "Assuntu mensajen"}),
            "mensajen": forms.Textarea(attrs={"placeholder": "Hakerek mensajen...", "rows": 5}),
        }
