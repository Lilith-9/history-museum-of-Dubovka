from django import forms
from .models import Exhibit, Section


class ExhibitForm(forms.ModelForm):
    """Форма для добавления/редактирования экспоната"""

    class Meta:
        model = Exhibit
        fields = ['topic', 'section', 'name', 'information', 'photography']
        widgets = {
            'topic': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите тему'
            }),
            'section': forms.Select(attrs={
                'class': 'form-control'
            }),
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите название'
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
            'topic': 'Тема',
            'section': 'Раздел',
            'name': 'Название',
            'information': 'Информация',
            'photography': 'Фотография',
        }

    def clean_topic(self):
        topic = self.cleaned_data.get('topic')
        if not topic:
            raise forms.ValidationError("Тема обязательна для заполнения")
        return topic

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