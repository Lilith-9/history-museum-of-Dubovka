from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Exhibit, Section
from .forms import ExhibitForm, SearchForm


def is_staff_user(user):
    """Проверка, является ли пользователь сотрудником"""
    return user.is_staff or user.is_superuser


def get_sections():
    """Получение всех разделов для сайдбара"""
    return Section.objects.all()


def index(request):
    """Главная страница"""
    sections = get_sections()
    recent_exhibits = Exhibit.objects.all()[:6]
    context = {
        'sections': sections,
        'recent_exhibits': recent_exhibits,
        'total_exhibits': Exhibit.objects.count(),
    }
    return render(request, 'main/index.html', context)


def catalog(request):
    """Каталог всех экспонатов"""
    exhibits_list = Exhibit.objects.all().select_related('section')
    sections = get_sections()

    # Фильтрация по разделу
    section_id = request.GET.get('section')
    if section_id:
        exhibits_list = exhibits_list.filter(section_id=section_id)

    # Пагинация
    paginator = Paginator(exhibits_list, 12)
    page_number = request.GET.get('page')
    exhibits = paginator.get_page(page_number)

    context = {
        'exhibits': exhibits,
        'sections': sections,
        'current_section': section_id,
    }
    return render(request, 'main/catalog.html', context)


def exhibit_detail(request, pk):
    """Детальная информация об экспонате"""
    exhibit = get_object_or_404(Exhibit, pk=pk)
    sections = get_sections()
    context = {
        'exhibit': exhibit,
        'sections': sections,
    }
    return render(request, 'main/exhibit_detail.html', context)


def search(request):
    """Поиск по каталогу"""
    form = SearchForm(request.GET)
    exhibits = []
    query = ''
    sections = get_sections()

    if form.is_valid():
        query = form.cleaned_data.get('query', '')
        if query:
            exhibits = Exhibit.objects.filter(
                Q(topic__icontains=query) |
                Q(name__icontains=query) |
                Q(information__icontains=query) |
                Q(section__name__icontains=query)
            ).select_related('section')

    context = {
        'form': form,
        'exhibits': exhibits,
        'query': query,
        'results_count': len(exhibits) if exhibits else 0,
        'sections': sections,
    }
    return render(request, 'main/search.html', context)


@login_required
@user_passes_test(is_staff_user)
def add_exhibit(request):
    """Добавление нового экспоната"""
    sections = get_sections()
    if request.method == 'POST':
        form = ExhibitForm(request.POST, request.FILES)
        if form.is_valid():
            exhibit = form.save(commit=False)
            exhibit.created_by = request.user
            exhibit.save()
            messages.success(request, f'Экспонат "{exhibit.name}" успешно добавлен!')
            return redirect('main:exhibit_detail', pk=exhibit.pk)
    else:
        form = ExhibitForm()

    context = {
        'form': form,
        'title': 'Добавить экспонат',
        'sections': sections,
    }
    return render(request, 'main/add_exhibit.html', context)


@login_required
@user_passes_test(is_staff_user)
def edit_exhibit(request, pk):
    """Редактирование экспоната"""
    exhibit = get_object_or_404(Exhibit, pk=pk)
    sections = get_sections()

    if request.method == 'POST':
        form = ExhibitForm(request.POST, request.FILES, instance=exhibit)
        if form.is_valid():
            form.save()
            messages.success(request, f'Экспонат "{exhibit.name}" успешно обновлен!')
            return redirect('main:exhibit_detail', pk=exhibit.pk)
    else:
        form = ExhibitForm(instance=exhibit)

    context = {
        'form': form,
        'exhibit': exhibit,
        'title': f'Редактировать: {exhibit.name}',
        'sections': sections,
    }
    return render(request, 'main/edit_exhibit.html', context)


@login_required
@user_passes_test(is_staff_user)
def delete_exhibit(request, pk):
    """Удаление экспоната"""
    exhibit = get_object_or_404(Exhibit, pk=pk)
    sections = get_sections()

    if request.method == 'POST':
        exhibit_name = exhibit.name
        exhibit.delete()
        messages.success(request, f'Экспонат "{exhibit_name}" удален!')
        return redirect('main:catalog')

    context = {
        'exhibit': exhibit,
        'sections': sections,
    }
    return render(request, 'main/delete_confirm.html', context)