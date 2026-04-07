from django.db import models


class App(models.Model):
    CATEGORY_CHOICES = [
        ('all', 'All'),
        ('new', 'New'),
    ]

    name = models.CharField(max_length=100)
    bonus = models.CharField(max_length=20)
    withdraw = models.CharField(max_length=20)
    icon = models.URLField()
    download_link = models.URLField()
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES, default='all')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'App'
        verbose_name_plural = 'Apps'


class SiteSettings(models.Model):
    banner_image = models.ImageField(upload_to='banners/', blank=True, null=True)
    banner_url = models.URLField(blank=True, null=True)
    telegram_link = models.URLField(blank=True, null=True)

    def __str__(self):
        return 'Site Settings'

    class Meta:
        verbose_name = 'Site Setting'
        verbose_name_plural = 'Site Settings'
