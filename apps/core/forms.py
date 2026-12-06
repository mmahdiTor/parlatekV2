from django import forms
from .models import ContactMessage


class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "company", "phone", "topic", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "نام شما"}),
            "company": forms.TextInput(attrs={"placeholder": "نام مجموعه (اختیاری)"}),
            "phone": forms.TextInput(attrs={"placeholder": "شماره تماس"}),
            "topic": forms.Select(attrs={"class": "select-control"}),
            "message": forms.Textarea(attrs={"placeholder": "کمی درباره نیاز یا پروژه‌تان توضیح دهید...", "rows": 4}),
        }

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        if len(phone) < 7:
            raise forms.ValidationError("لطفاً شماره تماس معتبر وارد کنید.")
        return phone
