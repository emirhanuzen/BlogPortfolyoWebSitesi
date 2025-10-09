from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Project
from .forms import ProjectForm
from django.contrib import messages

# Create your views here.

def project_list(request):
    projects = Project.objects.filter(status='published').order_by('-created_at')
    return render(request, 'portfolio/project_list.html', {'projects': projects})

def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug, status='published')
    project.views += 1
    project.save()
    return render(request, 'portfolio/project_detail.html', {'project': project})

@login_required
def create_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            messages.success(request, 'Projeniz başarıyla oluşturuldu.')
            return redirect('portfolio:project_detail', slug=project.slug)
    else:
        form = ProjectForm()
    return render(request, 'portfolio/create_project.html', {'form': form})

@login_required
def edit_project(request, slug):
    project = get_object_or_404(Project, slug=slug, owner=request.user)
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, 'Proje başarıyla güncellendi.')
            return redirect('portfolio:project_detail', slug=project.slug)
    else:
        form = ProjectForm(instance=project)
    return render(request, 'portfolio/project_form.html', {'form': form})
