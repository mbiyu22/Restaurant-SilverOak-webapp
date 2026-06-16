from .models import reservationForm
from django import forms

class reserveView(forms.ModelForm):
    class Meta:
        fields='__all__'
        model=reservationForm
        widgets={
            'firstName':forms.TextInput(attrs={'placeholder':'Enter firstname...'}),
            'lastName':forms.TextInput(attrs={'placeholder':'Enter lastname'}),
            'phoneNumber':forms.TextInput(attrs={'type':'tel','placeholder':'+254712345678'}),
            'guestnumber':forms.NumberInput(attrs={'min':1}),
            'comment':forms.Textarea(attrs={'row':4,'placeholder':'write any prefference of the reservations'}),
            'reservationTime':forms.TimeInput(attrs={'type':'time'}),
            'reservationDate':forms.DateInput(attrs={'type':'date'}),
        }