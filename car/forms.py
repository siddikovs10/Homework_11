from django import forms
from .models import Car

class CommentForm(forms.Form):
    text = forms.CharField(max_length=500, label="Comment", widget=forms.TextInput(
        attrs={
            "style": "width:100%; border-radius: 20px; padding: 10px; margin: 10px;",
            "placeholder": "Comment"
        }
    ))

class CarsForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = "__all__"

class CarsFormEdit(forms.ModelForm):
    class Meta:
        model = Car
        fields = "__all__"
        exclude = ["id"]