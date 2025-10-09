from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .forms import ProfileForm, UserRegistrationForm
from .models import Profile

# Create your views here.

def register_view(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Kullanıcıyı otomatik olarak giriş yap
            login(request, user)
            messages.success(request, 'Hesabınız başarıyla oluşturuldu ve giriş yaptınız.')
            return redirect('home:home')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = UserRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        if not username or not password:
            messages.error(request, 'Lütfen kullanıcı adı ve şifre giriniz.')
            return render(request, 'accounts/login.html')
            
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Başarıyla giriş yaptınız.')
            return redirect('home:home')
        else:
            messages.error(request, 'Kullanıcı adı veya şifre hatalı. Lütfen bilgilerinizi kontrol edin.')
    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    messages.success(request, 'Başarıyla çıkış yaptınız.')
    return redirect('home:home')

def profile_view(request, username):
    user = get_object_or_404(User, username=username)
    
    # Eksik profil varsa oluştur
    if not hasattr(user, 'profile'):
        Profile.objects.create(user=user)
    
    context = {
        'profile_user': user,
        'is_owner': request.user == user
    }
    
    return render(request, 'accounts/profile.html', context)

@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=request.user.profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profiliniz başarıyla güncellendi.')
            return redirect('accounts:profile', username=request.user.username)
    else:
        form = ProfileForm(instance=request.user.profile)
    
    return render(request, 'accounts/edit_profile.html', {
        'form': form
    })
