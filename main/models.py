from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Section(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название раздела")
    description = models.TextField(blank=True, verbose_name="Описание")
    color = models.CharField(
        max_length=7,
        default='#c9a86a',
        verbose_name="Цвет полоски",
        help_text="HEX-цвет, например #c9a86a"
    )

    class Meta:
        verbose_name = "Раздел"
        verbose_name_plural = "Разделы"
        ordering = ['name']

    def __str__(self):
        return self.name

class Exhibit(models.Model):
    """Экспонаты музея"""
    material = models.CharField(max_length=200, blank=True, verbose_name="Материал")
    section = models.ForeignKey(
        Section,
        on_delete=models.CASCADE,
        related_name='exhibits',
        verbose_name="Раздел"
    )
    name = models.CharField(max_length=200, verbose_name="Название")
    information = models.TextField(verbose_name="Описание")
    photography = models.ImageField(
        upload_to='photos/%Y/%m/%d/',
        blank=True,
        null=True,
        verbose_name="Фотография"
    )
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='created_exhibits',
        verbose_name="Кем создано"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

    class Meta:
        verbose_name = "Экспонат"
        verbose_name_plural = "Экспонаты"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.topic} - {self.name}"

    def get_absolute_url(self):
        return reverse('main:exhibit_detail', kwargs={'pk': self.pk})

    def delete(self, *args, **kwargs):
        """Удаление файла фото при удалении записи"""
        if self.photography:
            self.photography.delete(save=False)
        super().delete(*args, **kwargs)