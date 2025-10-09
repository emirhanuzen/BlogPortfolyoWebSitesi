from django.db import models
from django.utils.translation import gettext_lazy as _

# Create your models here.

class HeroImage(models.Model):
    title = models.CharField(_('Başlık'), max_length=100)
    image = models.ImageField(_('Görsel'), upload_to='hero_images/')
    is_active = models.BooleanField(_('Aktif'), default=True)
    created_at = models.DateTimeField(_('Oluşturulma Tarihi'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Güncellenme Tarihi'), auto_now=True)

    class Meta:
        verbose_name = _('Hero Görsel')
        verbose_name_plural = _('Hero Görseller')
        ordering = ['-created_at']

    def __str__(self):
        return self.title
