import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'NewsPaper.settings')
django.setup()

from news.models import Post

# Удалить все новости
Post.objects.filter(post_type=Post.NEWS).delete()
print("Все новости удалены.")