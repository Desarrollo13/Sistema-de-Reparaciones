from django import forms
from .models import OrdenReparacion
from cliente.models import Cliente
from .models import Equipo
from django.contrib.auth.models import Group


class OrdenForm(forms.ModelForm):

    cliente = forms.ModelChoiceField(
        queryset=Cliente.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model = OrdenReparacion
        fields = ['cliente', 'equipo', 'descripcion_falla', 'costo_total', 'tecnico']
        widgets = {
            'equipo': forms.Select(attrs={'class': 'form-control'}),
            'descripcion_falla': forms.Textarea(attrs={'class': 'form-control'}),
            'costo_total': forms.NumberInput(attrs={'class': 'form-control'}),
            'tecnico': forms.Select(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # 🔹 SOLO técnicos reales
        grupo_tecnicos = Group.objects.get(name="Tecnicos")
        self.fields['tecnico'].queryset = grupo_tecnicos.user_set.all()

        # 🔹 Inicialmente sin equipos
        self.fields['equipo'].queryset = Equipo.objects.none()

        # 🔹 Si hay cliente seleccionado
        if 'cliente' in self.data:
            try:
                cliente_id = int(self.data.get('cliente'))
                self.fields['equipo'].queryset = Equipo.objects.filter(cliente_id=cliente_id)
            except (ValueError, TypeError):
                pass