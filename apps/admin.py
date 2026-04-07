from django.contrib import admin
from .models import App, SiteSettings


class SiteSettingsAdmin(admin.ModelAdmin):
    fields = ('banner_image', 'banner_url', 'telegram_link')


admin.site.register(App)
admin.site.register(SiteSettings, SiteSettingsAdmin)
