import os
import django

# Указываем путь к настройкам проекта
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'NewsPaper.settings')

django.setup()

from django.contrib.auth.models import User
from news.models import Author, Category, Post, Comment, PostCategory

# Создаем двух пользователей
user1, _ = User.objects.get_or_create(username='user1')
user2, _ = User.objects.get_or_create(username='user2')

# Создаем авторов, связанных с пользователями
Author.objects.get_or_create(user=user1)
Author.objects.get_or_create(user=user2)

# Создаем категории, избегая дублирования
category_names = ['Спорт', 'Политика', 'Образование', 'Технологии']
categories = []

for name in category_names:
    category, _ = Category.objects.get_or_create(name=name)
    categories.append(category)

# Создаем 2 статьи и 1 новость
post1, _ = Post.objects.get_or_create(
    author=Author.objects.get(user=user1),
    post_type=Post.ARTICLE,
    title='Первый пост',
    text='Это текст первого поста, очень интересный и длинный, чтобы было что показывать в preview.'
)

post2, _ = Post.objects.get_or_create(
    author=Author.objects.get(user=user2),
    post_type=Post.ARTICLE,
    title='Второй пост',
    text='Текст второго поста, он тоже длинный и содержит много информации.'
)

news1, _ = Post.objects.get_or_create(
    author=Author.objects.get(user=user1),
    post_type=Post.NEWS,
    title='Новость дня',
    text='Эксклюзивная новость, которая происходит прямо сейчас!'
)


# Назначаем категории постам (минимум в одной статье/новости должно быть минимум 2 категории)
PostCategory.objects.get_or_create(post=post1, category=categories[0])  # Спорт
PostCategory.objects.get_or_create(post=post1, category=categories[1])  # Политика

PostCategory.objects.get_or_create(post=post2, category=categories[2])  # Образование

PostCategory.objects.get_or_create(post=news1, category=categories[3])  # Технологии
PostCategory.objects.get_or_create(post=news1, category=categories[0])  # Спорт

# Создаем комментарии к постам
comment1, _ = Comment.objects.get_or_create(post=post1, user=user1, text='Отличная статья!')
comment2, _ = Comment.objects.get_or_create(post=post2, user=user2, text='Интересно, спасибо!')
comment3, _ = Comment.objects.get_or_create(post=news1, user=user2, text='Очень важная новость!')
comment4, _ = Comment.objects.get_or_create(post=post1, user=user2, text='Я не согласен!')

# Увеличиваем и уменьшаем рейтинги постов и комментариев
post1.like()
post1.like()
post2.like()
news1.dislike()

comment1.like()
comment2.dislike()
comment3.like()
comment4.like()

# Обновляем рейтинги авторов
author1 = Author.objects.get(user=user1)
author2 = Author.objects.get(user=user2)

author1.update_rating()
author2.update_rating()

# Выводим лучшего пользователя
best_author = Author.objects.order_by('-rating').first()
print(f'Лучший пользователь: {best_author.user.username}, рейтинг: {best_author.rating}')

# Находим лучшую статью по рейтингу
best_post = Post.objects.order_by('-rating').first()
print(f'Дата: {best_post.created_at}')
print(f'Автор: {best_post.author.user.username}')
print(f'Рейтинг: {best_post.rating}')
print(f'Заголовок: {best_post.title}')
print(f'Превью: {best_post.preview()}')

# Выводим все комментарии к этой статье
comments_on_post = Comment.objects.filter(post=best_post)
print('Комментарии к лучшей статье:')
for c in comments_on_post:
    print(f'Дата: {c.created_at}, пользователь: {c.user.username}, рейтинг: {c.rating}')
    print(f'Текст: {c.text}')
