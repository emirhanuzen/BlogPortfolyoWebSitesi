from django.shortcuts import render
from blog.models import Post
from portfolio.models import Project, Category
from django.db.models import Count

def home(request):
    # Son 6 blog yazısı
    latest_posts = Post.objects.filter(is_published=True).order_by('-created_at')[:6]
    
    # En çok yorum alan 6 blog yazısı (popüler)
    popular_posts = Post.objects.filter(is_published=True).annotate(
        comment_count=Count('comments')
    ).order_by('-comment_count')[:6]
    
    # Son 6 portfolyo projesi
    projects = Project.objects.filter(is_published=True).order_by('-created_at')[:6]
    
    # Tüm kategoriler
    categories = Category.objects.all()
    
    context = {
        'latest_posts': latest_posts,
        'popular_posts': popular_posts,
        'projects': projects,
        'categories': categories,
    }
    
    return render(request, 'home.html', context) 