from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Post, Comment, Category, PostReaction
from portfolio.models import Project
from .forms import PostForm, CommentForm
from django.contrib import messages
from django.db.models import Count

# Create your views here.

def home(request):
    # Son blog yazıları
    recent_posts = Post.objects.filter(is_published=True).order_by('-created_at')[:5]
    
    # Popüler blog yazıları (en çok görüntülenen)
    popular_posts = Post.objects.filter(is_published=True).order_by('-views')[:5]
    
    # Popüler portfolyo projeleri
    popular_projects = Project.objects.filter(is_published=True).order_by('-views')[:5]
    
    context = {
        'recent_posts': recent_posts,
        'popular_posts': popular_posts,
        'popular_projects': popular_projects,
    }
    
    return render(request, 'blog/home.html', context)

def post_list(request):
    posts = Post.objects.filter(status='published').order_by('-created_at')
    return render(request, 'blog/post_list.html', {'posts': posts})

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, status='published')
    comments = post.comments.all().order_by('-created_at')
    
    # Like/Dislike sayılarını hesapla
    like_count = post.reactions.filter(reaction_type='like').count()
    dislike_count = post.reactions.filter(reaction_type='dislike').count()
    
    # Kullanıcının mevcut reaksiyonunu kontrol et
    user_reaction = None
    if request.user.is_authenticated:
        reaction = post.reactions.filter(user=request.user).first()
        if reaction:
            user_reaction = reaction.reaction_type
    
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            messages.success(request, 'Yorumunuz başarıyla eklendi.')
            return redirect('blog:post_detail', slug=slug)
    else:
        form = CommentForm()
    
    return render(request, 'blog/post_detail.html', {
        'post': post,
        'comments': comments,
        'form': form,
        'like_count': like_count,
        'dislike_count': dislike_count,
        'user_reaction': user_reaction
    })

def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    posts = Post.objects.filter(category=category, status='published').order_by('-created_at')
    return render(request, 'blog/category_detail.html', {
        'category': category,
        'posts': posts
    })

@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Blog yazısı başarıyla oluşturuldu.')
            return redirect('blog:post_detail', slug=post.slug)
    else:
        form = PostForm()
    return render(request, 'blog/post_form.html', {'form': form})

@login_required
def edit_post(request, slug):
    post = get_object_or_404(Post, slug=slug, author=request.user)
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Blog yazısı başarıyla güncellendi.')
            return redirect('blog:post_detail', slug=post.slug)
    else:
        form = PostForm(instance=post)
    return render(request, 'blog/post_form.html', {'form': form})

@login_required
def delete_post(request, slug):
    post = get_object_or_404(Post, slug=slug, author=request.user)
    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Blog yazısı başarıyla silindi.')
        return redirect('blog:post_list')
    return render(request, 'blog/post_confirm_delete.html', {'post': post})

@login_required
def add_comment(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            messages.success(request, 'Yorumunuz başarıyla eklendi.')
        else:
            messages.error(request, 'Yorum eklenirken bir hata oluştu. Lütfen tekrar deneyin.')
    return redirect('blog:post_detail', slug=slug)

@login_required
def like_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.user in post.reactions.filter(reaction_type='like'):
        post.reactions.filter(user=request.user, reaction_type='like').delete()
    else:
        post.reactions.filter(user=request.user).delete()
        post.reactions.create(user=request.user, reaction_type='like')
    return redirect('blog:post_detail', slug=slug)

@login_required
def dislike_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.user in post.reactions.filter(reaction_type='dislike'):
        post.reactions.filter(user=request.user, reaction_type='dislike').delete()
    else:
        post.reactions.filter(user=request.user).delete()
        post.reactions.create(user=request.user, reaction_type='dislike')
    return redirect('blog:post_detail', slug=slug)
