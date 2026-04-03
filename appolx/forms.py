from django import forms

from .models import *

class ProductForm(forms.ModelForm):
    class Meta:
        model = Prdouct
        exclude = ['us']
        # fields='__all__'

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields='__all__'