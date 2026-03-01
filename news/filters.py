import django_filters
from .models import Post
from django import forms

class NewsFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(field_name='title', lookup_expr='icontains', label='Название')
    author_name = django_filters.CharFilter(field_name='author__user__first_name', lookup_expr='icontains', label='Автор')
    date = django_filters.DateFilter(
        field_name='created_at',
        lookup_expr='date',
        widget=forms.DateInput(attrs={'type': 'date'}),
        label='Дата'
    )

    class Meta:
        model = Post
        fields = ['name', 'author_name', 'date']