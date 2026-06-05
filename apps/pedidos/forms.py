from django import forms
from .models import Pedido

class PedidoConfirmarForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['direccion_entrega', 'telefono']
        widgets = {
            'direccion_entrega': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej. Calle Falsa 123, Depto 4B',
                'required': True
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej. +56 9 1234 5678',
                'required': True
            }),
        }
