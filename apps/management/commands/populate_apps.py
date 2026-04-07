from django.core.management.base import BaseCommand
from apps.models import App

class Command(BaseCommand):
    help = 'Populate the database with apps from static data'

    def handle(self, *args, **options):
        # Clear existing apps
        App.objects.all().delete()
        self.stdout.write('Cleared existing apps')

        # App data
        apps_data = [
            {'name': 'Ok Rummy', 'bonus': '₹150', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=1', 'download_url': '#', 'category': 'all'},
            {'name': 'Rumble Rummy', 'bonus': '₹51', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=2', 'download_url': '#', 'category': 'all'},
            {'name': 'Game Rummy', 'bonus': '₹60', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=3', 'download_url': '#', 'category': 'all'},
            {'name': 'Spin 777', 'bonus': '₹92', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=4', 'download_url': '#', 'category': 'all'},
            {'name': 'Jaiho 777', 'bonus': '₹85', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=5', 'download_url': '#', 'category': 'all'},
            {'name': 'Club INR', 'bonus': '₹85', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=6', 'download_url': '#', 'category': 'all'},
            {'name': 'Top Rummy', 'bonus': '₹57', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=7', 'download_url': '#', 'category': 'all'},
            {'name': 'Rummy Ludo', 'bonus': '₹41', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=8', 'download_url': '#', 'category': 'all'},
            {'name': 'IND Rummy', 'bonus': '₹76', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=9', 'download_url': '#', 'category': 'all'},
            {'name': 'Joy Rummy', 'bonus': '₹51', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=10', 'download_url': '#', 'category': 'all'},
            {'name': 'Boss Rummy', 'bonus': '₹51', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=11', 'download_url': '#', 'category': 'all'},
            {'name': 'INR Rummy', 'bonus': '₹58', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=12', 'download_url': '#', 'category': 'all'},
            {'name': 'Rani Slots', 'bonus': '₹31', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=13', 'download_url': '#', 'category': 'new'},
            {'name': 'Goa Slots', 'bonus': '₹86', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=14', 'download_url': '#', 'category': 'new'},
            {'name': 'Winzo Rummy', 'bonus': '₹51', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=15', 'download_url': '#', 'category': 'new'},
            {'name': 'Spin 2x', 'bonus': '₹41', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=16', 'download_url': '#', 'category': 'new'},
            {'name': 'Spin Crush', 'bonus': '₹89', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=17', 'download_url': '#', 'category': 'new'},
            {'name': 'Share Slots', 'bonus': '₹110', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=18', 'download_url': '#', 'category': 'new'},
            {'name': 'Yono 777', 'bonus': '₹80', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=19', 'download_url': '#', 'category': 'new'},
            {'name': 'Gogo Rummy', 'bonus': '₹60', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=20', 'download_url': '#', 'category': 'new'},
            {'name': 'Slots Spin', 'bonus': '₹100', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=21', 'download_url': '#', 'category': 'new'},
            {'name': 'Spin Winner', 'bonus': '₹70', 'min_withdraw': '₹100', 'image_url': 'https://placehold.co/50x50/d40000/fff?text=22', 'download_url': '#', 'category': 'new'},
        ]

        # Create apps
        for app_data in apps_data:
            App.objects.create(**app_data)
            self.stdout.write(f'Created app: {app_data["name"]}')

        self.stdout.write(self.style.SUCCESS('Successfully populated the database with 22 apps'))