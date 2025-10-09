from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
from django.utils import timezone

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    image = models.ImageField(_('Profil Fotoğrafı'), upload_to='profile_images/', default='profile_images/default.jpg')
    bio = models.TextField(_('Hakkımda'), blank=True)
    created_at = models.DateTimeField(_('Oluşturulma Tarihi'), default=timezone.now)
    updated_at = models.DateTimeField(_('Güncellenme Tarihi'), auto_now=True)

    class Meta:
        verbose_name = _('Profil')
        verbose_name_plural = _('Profiller')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username}'s Profile"
