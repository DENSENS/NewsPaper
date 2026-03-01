from django.shortcuts import render, get_object_or_404
from django.views.generic import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.core.paginator import Paginator
from .models import Post
from .filters import NewsFilter

def news_list(request):
    news_qs = Post.objects.filter(post_type=Post.NEWS).order_by('-created_at')
    paginator = Paginator(news_qs, 10)  # показывать по 10 новостей на странице
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'news/news_list.html', {'page_obj': page_obj})

def news_detail(request, id):
    news = get_object_or_404(Post, id=id, post_type=Post.NEWS)
    return render(request, 'news/news_detail.html', {'news': news})

def news_search(request):
    qs = Post.objects.filter(post_type=Post.NEWS).order_by('-created_at')
    f = NewsFilter(request.GET, queryset=qs)
    return render(request, 'news/news_search.html', {'filter': f})

# Классы для CRUD страниц
class NewsCreate(CreateView):
    model = Post
    fields = ['title', 'text']
    template_name = 'news/post_form.html'

    def form_valid(self, form):
        post = form.save(commit=False)
        post.post_type = Post.NEWS
        post.save()
        return super().form_valid(form)

class NewsUpdate(UpdateView):
    model = Post
    fields = ['title', 'text']
    template_name = 'news/post_form.html'

class NewsDelete(DeleteView):
    model = Post
    success_url = reverse_lazy('news_list')
    template_name = 'news/post_confirm_delete.html'