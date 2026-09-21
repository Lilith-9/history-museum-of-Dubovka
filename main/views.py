from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Exhibit, Section
from .forms import ExhibitForm, SearchForm
from django.contrib.auth import logout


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
    sections = Section.objects.all()

    # Фильтрация по разделу
    section_id = request.GET.get('section')
    current_section_obj = None
    if section_id:
        exhibits_list = exhibits_list.filter(section_id=section_id)
        current_section_obj = Section.objects.filter(id=section_id).first()

    # Пагинация
    paginator = Paginator(exhibits_list, 12)
    page_number = request.GET.get('page')
    exhibits = paginator.get_page(page_number)

    context = {
        'exhibits': exhibits,
        'sections': sections,
        'current_section': section_id,
        'current_section_obj': current_section_obj,  # ← новый объект для заголовка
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
    """Поиск по каталогу (работает с русскими буквами)"""
    form = SearchForm(request.GET)
    exhibits = []
    query = ''
    sections = get_sections()

    if form.is_valid():
        query = form.cleaned_data.get('query', '').strip()
        if query:
            query_lower = query.lower()

            # Ищем в Python — регистронезависимо для кириллицы
            all_exhibits = Exhibit.objects.all().select_related('section')
            exhibits = [
                e for e in all_exhibits
                if query_lower in (e.topic or '').lower()
                   or query_lower in (e.name or '').lower()
                   or query_lower in (e.information or '').lower()
                   or query_lower in (e.section.name or '').lower()
            ]

    context = {
        'form': form,
        'exhibits': exhibits,
        'query': query,
        'results_count': len(exhibits),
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


def logout_view(request):
    """Выход из аккаунта"""
    logout(request)
    return redirect('main:index')