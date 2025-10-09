from django.shortcuts import render
from .models import HeroImage
from blog.models import Post, Category
from portfolio.models import Project
from django.contrib.auth.models import User
from django.db.models import Q

def home(request):
    # Son blog yazıları
    latest_posts = Post.objects.filter(status='published').order_by('-created_at')[:3]
    
    # Kategoriler
    categories = Category.objects.all()
    
    # Son projeler
    latest_projects = Project.objects.filter(status='published').order_by('-created_at')[:3]
    
    context = {
        'latest_posts': latest_posts,
        'categories': categories,
        'latest_projects': latest_projects,
    }
    
    return render(request, 'home/home.html', context)

def search(request):
    query = request.GET.get('q', '')
    search_users = request.GET.get('search_users', 'on') == 'on'
    search_blogs = request.GET.get('search_blogs', 'on') == 'on'
    search_portfolios = request.GET.get('search_portfolios', 'on') == 'on'
    
    users = []
    posts = []
    projects = []
    
    if query:
        if search_users:
            users = User.objects.filter(
                Q(username__icontains=query) |
                Q(first_name__icontains=query) |
                Q(last_name__icontains=query) |
                Q(email__icontains=query)
            ).distinct()
        
        if search_blogs:
            posts = Post.objects.filter(
                Q(title__icontains=query) |
                Q(content__icontains=query) |
                Q(author__username__icontains=query) |
                Q(author__first_name__icontains=query) |
                Q(author__last_name__icontains=query)
            ).filter(status='published').distinct()
        
        if search_portfolios:
            projects = Project.objects.filter(
                Q(title__icontains=query) |
                Q(description__icontains=query) |
                Q(owner__username__icontains=query) |
                Q(owner__first_name__icontains=query) |
                Q(owner__last_name__icontains=query)
            ).filter(status='published').distinct()
    
    context = {
        'query': query,
        'users': users,
        'posts': posts,
        'projects': projects,
        'search_users': search_users,
        'search_blogs': search_blogs,
        'search_portfolios': search_portfolios,
    }
    
    return render(request, 'home/search_results.html', context)
