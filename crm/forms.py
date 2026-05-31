from django import forms
from .models import User, Course,HomeWork


class CourseForm(forms.Form):

    teacher = forms.ModelChoiceField(
        queryset=User.objects.filter(role='Teacher').all(),
        label='Course Teacher',    
    )

    title = forms.CharField(
        max_length=45, 
       
    )
    price = forms.DecimalField(max_digits=10, decimal_places=2)
    description = forms.CharField(
        required=False,
         widget=forms.Textarea(attrs={'class':'form-smth', 'placeholder':'Enter desc....'}) 
         )  
 
class HomeWorkForm(forms.ModelForm):

    class Meta:
        model = HomeWork
        fields = [
            'course', 'description', 'deadline'
        ]
