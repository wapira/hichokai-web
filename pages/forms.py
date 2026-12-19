from django import forms
from django.db import models

class ContactCategory(models.TextChoices):
    JOIN = 'join', '入部・見学'
    REQUEST = 'request', '演奏依頼'
    OTHER = 'other', 'その他'

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, label='お名前')
    email = forms.EmailField(label='メールアドレス')
    category = forms.ChoiceField(choices=ContactCategory.choices, label='お問い合わせの種類')
    message = forms.CharField(widget=forms.Textarea, max_length=2000, label='お問い合わせ内容')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})