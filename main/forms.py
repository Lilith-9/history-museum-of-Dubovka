from django import forms
from .models import Exhibit, Section


class ExhibitForm(forms.ModelForm):
    """Форма для добавления/редактирования экспоната"""

    class Meta:
        model = Exhibit
        fields = ['section', 'name', 'material', 'information', 'photography']
        widgets = {
            'section': forms.Select(attrs={
                'class': 'form-control'
            }),
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите название'
            }),
            'material': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите материал'
            }),
            'information': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Введите информацию об экспонате'
            }),
            'photography': forms.FileInput(attrs={
                'class': 'form-control'
            }),
        }
        labels = {
            'section': 'Раздел',
            'name': 'Название',
            'material': 'Материал',
            'information': 'Описание',
            'photography': 'Фотография',
        }


    def clean_section(self):
        section = self.cleaned_data.get('section')
        if not section:
            raise forms.ValidationError("Раздел обязателен для заполнения")
        return section


class SearchForm(forms.Form):
    """Форма для поиска"""
    query = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Поиск по каталогу...'
        }),
        label=''
    )