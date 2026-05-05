from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        # kolom yang bisa diisi user
        fields = ['name','category','price','stock']
        
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama Barang'}),
            'category': forms.TextInput(attrs={'class': 'form-control','placeholder': 'Kategori'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control'})
        }