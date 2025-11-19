from django import forms
from django.contrib.auth.models import User
from django.forms import CheckboxInput

from file_upload.models import FileUpload


class UploadFileForm(forms.ModelForm):
    send_email = forms.BooleanField(initial=False, required=False)

    class Meta:
        model = FileUpload
        fields = ['file', 'assigned_user', 'send_email']
        widgets = {'send_email': CheckboxInput()}

    def __init__(self, *args, **kwargs):
        super(UploadFileForm, self).__init__(*args, **kwargs)
        self.fields['assigned_user'].queryset = User.objects.filter(groups__name='Client')


class TokenPageForm(forms.ModelForm):
    class Meta:
        model = FileUpload
        fields = ['token']


