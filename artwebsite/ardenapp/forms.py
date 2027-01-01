from django import forms
from captcha.fields import CaptchaField

#https://daniel-weninger.com/blog/contact-me-form/
class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)
    captcha = CaptchaField(error_messages={'invalid': 'Please enter the correct captcha code.'})