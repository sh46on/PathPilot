from django import forms
# from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import get_user_model

User = get_user_model()




class Registration(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        # fields = ['first_name', 'last_name', 'username', 'email', 'phone', 'district', 'city', 'password']
        fields = ['first_name', 'last_name', 'username', 'email', 'password']



from .models import District

class DistrictForm(forms.ModelForm):
    class Meta:
        model = District
        fields = ['name', 'state', 'description', 'images','latitude','longitude']


from django import forms
from .models import Gallery

class PhotoForm(forms.ModelForm):
    class Meta:
        model = Gallery
        fields = ['title', 'image']
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Give your photo a title...',
                'class': 'form-control'
            }),
            'image': forms.FileInput(attrs={
                'class': 'file-upload-input'
            })
        }


from django import forms
from .models import LocalIssues

class LocalIssueForm(forms.ModelForm):
    class Meta:
        model = LocalIssues
        fields = ['district', 'content']
        widgets = {
            'district': forms.Select(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }