from django import forms

class UserSignUpForm(forms.Form):
    first_name = forms.CharField(label="First Name", max_length=30)
    last_name = forms.CharField(label = "Last Name", max_length=30)
    username = forms.CharField(label='Username', max_length=30)
    email = forms.EmailField(label = "Email")
    password_1 = forms.CharField(label = "Password", widget = forms.PasswordInput)
    password_2 = forms.CharField(label = "Confirm Password", widget = forms.PasswordInput)


class UserLoginForm(forms.Form):
    username = forms.CharField(label='Username', max_length=30)
    password = forms.CharField(label='Password', widget=forms.PasswordInput)