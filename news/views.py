from django.shortcuts import render, get_object_or_404
from .models import Post

def news_list(request):
    news_list = Post.objects.filter(post_type=Post.NEWS).order_by('-created_at')
    return render(request, 'news/news_list.html', {'news_list': news_list})

def news_detail(request, id):
    news = get_object_or_404(Post, id=id, post_type=Post.NEWS)
    return render(request, 'news/news_detail.html', {'news': news})