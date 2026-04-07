from django.core.management.base import BaseCommand

from apps.models import SiteSettings

class Command(BaseCommand):

    help = 'Ensure SiteSettings object exists with default telegram link'

    def handle(self, *args, **options):

        if not SiteSettings.objects.exists():

            SiteSettings.objects.create(telegram_link='https://t.me/+qOxRSpYhaaU4ZTZl')

            self.stdout.write(self.style.SUCCESS('SiteSettings created with default telegram link.'))

        else:

            self.stdout.write('SiteSettings already exists.')