from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

class Project(models.Model):
    STATUS_CHOICES = [
        ('published', 'Yayında'),
        ('draft', 'Taslak'),
    ]
    title = models.CharField(max_length=200, verbose_name='Başlık')
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(verbose_name='Açıklama')
    image = models.ImageField(upload_to='portfolio_images/', verbose_name='Görsel', blank=True, null=True)
    full_name = models.CharField(max_length=100, verbose_name='Ad Soyad', blank=True, null=True)
    about = models.TextField(verbose_name='Hakkımda', blank=True, null=True)
    email = models.EmailField(verbose_name='E-posta', blank=True, null=True)
    phone = models.CharField(max_length=20, verbose_name='Telefon', blank=True, null=True)
    location = models.CharField(max_length=100, verbose_name='Konum', blank=True, null=True)
    website = models.URLField(verbose_name='Website', blank=True, null=True)
    github = models.URLField(verbose_name='GitHub', blank=True, null=True)
    linkedin = models.URLField(verbose_name='LinkedIn', blank=True, null=True)
    views = models.PositiveIntegerField(default=0, verbose_name='Görüntülenme Sayısı')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Oluşturulma Tarihi')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Güncellenme Tarihi')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft', verbose_name='Durum')
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects', verbose_name='Sahibi')

    class Meta:
        verbose_name = 'Proje'
        verbose_name_plural = 'Projeler'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

class Skill(models.Model):
    name = models.CharField(max_length=100, verbose_name='Yetenek Adı')
    percentage = models.IntegerField(verbose_name='Yüzde')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Oluşturulma Tarihi')

    class Meta:
        verbose_name = 'Yetenek'
        verbose_name_plural = 'Yetenekler'
        ordering = ['-percentage']

    def __str__(self):
        return f'{self.name} - %{self.percentage}'
