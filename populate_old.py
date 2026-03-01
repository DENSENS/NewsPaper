import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'NewsPaper.settings')
django.setup()

from django.contrib.auth.models import User
from news.models import Author, Category, Post, Comment, PostCategory

# Получение или создание пользователей
user1, _ = User.objects.get_or_create(username='user1')
user2, _ = User.objects.get_or_create(username='user2')

# Создаем авторов
Author.objects.get_or_create(user=user1)
Author.objects.get_or_create(user=user2)

# Создаем категории
category_names = ['Спорт', 'Политика', 'Образование', 'Технологии']
categories = []
for name in category_names:
    category, _ = Category.objects.get_or_create(name=name)
    categories.append(category)

# Создаем новости с реалистичным содержанием
news_data = [
    {
        'title': 'Мировой рекорд в спринте',
        'text': 'Бегун достиг невероятного времени за 100 метров, установив новый мировой рекорд.',
        'author': user1,
        'categories': [categories[0], categories[3]]
    },
    {
        'title': 'Новые технологии в смартфонах',
        'text': 'Производители представили новые модели телефонов с расширенными возможностями камеры и батареи.',
        'author': user2,
        'categories': [categories[3], categories[2]]
    },
    {
        'title': 'Политические перемены в стране',
        'text': 'На выборах победу одержала новая партия, обещающая радикальные реформы.',
        'author': user1,
        'categories': [categories[1]]
    },
    {
        'title': 'Образовательная реформа 2026',
        'text': 'Министерство образования предлагает новые стандарты обучения и вводит онлайн-курсы.',
        'author': user2,
        'categories': [categories[2]]
    },
    {
        'title': 'Популярного комика обозвари в прямом эфире. Цитата: ты поступил как редиска!',
        'text': 'Сегодня в прямом эфире обозвари популярного комика. Прозвучала такая цитата: ты поступил как редиска!',
        'author': user2,
        'categories': [categories[2]]
    }
]

# Создаем новости и назначаем категории
for data in news_data:
    post, created = Post.objects.get_or_create(
        author=Author.objects.get(user=data['author']),
        post_type=Post.NEWS,
        title=data['title'],
        text=data['text']
    )
    # Назначаем категории
    for cat in data['categories']:
        PostCategory.objects.get_or_create(post=post, category=cat)