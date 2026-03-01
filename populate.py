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

# Создаем первые новости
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
        'text': 'На выборах победила новая партия, обещающая радикальные реформы.',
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
        'title': 'Популярного комика обозвали в эфире',
        'text': 'Сегодня в прямом эфире обозвали популярного комика. Цитата: ты поступил как редиска!',
        'author': user2,
        'categories': [categories[2]]
    }
]

# Создай 10 дополнительных новостей (разных тем, разной длины)
additional_news = [
    {
        'title': 'Крупные достижения спортсменов',
        'text': 'На последних Олимпийских играх спортсмены показали рекордные результаты в плавании и легкой атлетике.',
        'author': user1,
        'categories': [categories[0]]
    },
    {
        'title': 'Обновление в сфере IT',
        'text': 'Компании представили новые версии операционных систем и расширили возможности искусственного интеллекта.',
        'author': user2,
        'categories': [categories[3], categories[2]]
    },
    {
        'title': 'Экологическая инициатива',
        'text': 'Множество городов по всему миру запускают программы по переработке отходов и продвижению зеленых технологий.',
        'author': user1,
        'categories': [categories[2], categories[3]]
    },
    {
        'title': 'Культурные события месяца',
        'text': 'Эксперты рассказывают о главных культурных событиях этого месяца в области театра, выставок и музыки.',
        'author': user2,
        'categories': [categories[2]]
    },
    {
        'title': 'Развитие научных исследований',
        'text': 'Ученые из разных стран объявили о новых открытиях в области генной инженерии и медицины.',
        'author': user1,
        'categories': [categories[2], categories[3]]
    },
    {
        'title': 'Экономический рост страны',
        'text': 'За последние кварталы экономика показывает рост, развивается экспорт и снижаются ставки инфляции.',
        'author': user2,
        'categories': [categories[1], categories[2]]
    },
    {
        'title': 'Обновление транспортной инфраструктуры',
        'text': 'Городские власти объявили о масштабных реконструкциях дорог, мостов и развязок.',
        'author': user1,
        'categories': [categories[0], categories[1]]
    },
    {
        'title': 'Наука и технологии',
        'text': 'Учёные разработали новые материалы для прочных и легких конструкций будущего.',
        'author': user2,
        'categories': [categories[3], categories[2]]
    },
    {
        'title': 'Образовательные проекты',
        'text': 'Школы вводят новые программы и цифровые платформы для обучения детей и взрослых.',
        'author': user1,
        'categories': [categories[2]]
    },
    {
        'title': 'Новые рекорды в спорте',
        'text': 'На мировых соревнованиях спортсмены побили предыдущие рекорды в плавании, беге и велоспорте.',
        'author': user2,
        'categories': [categories[0], categories[3]]
    }
]

# Создаем дополнительные новости
for item in additional_news:
    post, created = Post.objects.get_or_create(
        author=Author.objects.get(user=item['author']),
        post_type=Post.NEWS,
        title=item['title'],
        text=item['text']
    )
    for c in item['categories']:
        PostCategory.objects.get_or_create(post=post, category=c)