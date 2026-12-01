from django import forms
from django.contrib.auth.hashers import make_password
from catalogos.models import carrera
from usuarios.models import Usuario


class UsuarioForm(forms.ModelForm):

    class Meta:
        model = Usuario
        fields = [
            'nombre',
            'apellidos',
            'email',
            'password',
            'rol',
            'matricula',
            'telefono',
            'carrera',
            'activo',
        ]
        widgets = {
            'password': forms.PasswordInput(render_value=False),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['carrera'].queryset = carrera.objects.order_by('nombre')
        self.fields['carrera'].empty_label = 'Sin carrera asignada'

        if self.instance and self.instance.pk:
            self.fields['password'].required = False
            self.fields['password'].help_text = 'Dejar en blanco para conservar la contraseña actual.'

        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({'class': 'form-check-input'})
            elif isinstance(field.widget, forms.Select):
                field.widget.attrs.update({'class': 'form-select'})
            else:
                field.widget.attrs.update({'class': 'form-control'})

    def clean_matricula(self):
        matricula = self.cleaned_data.get('matricula')
        return matricula.strip() if matricula and matricula.strip() else None

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if not password:
            if self.instance and self.instance.pk:
                return self.instance.password
            raise forms.ValidationError('Este campo es obligatorio.')
        return make_password(password)
