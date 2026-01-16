from django import forms
from Todo.models import TodoModel

# class TodoModelForm(forms.Form):
class TodoModelForm(forms.ModelForm):
    class Meta:
        model=TodoModel
        # fields='__all__'
        exclude=['status','user']
        widgets={
            'title':forms.TextInput(attrs={'class':'form-control'}),
            'description':forms.Textarea(attrs={'class':'form-control'}),
            'final_date':forms.DateInput(attrs={'class':'form-control'})
        }