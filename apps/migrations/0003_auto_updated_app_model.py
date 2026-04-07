# Generated manually for updated App model

from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('apps', '0002_remove_app_image_app_image_url'),
    ]

    operations = [
        migrations.RenameField(
            model_name='app',
            old_name='download_url',
            new_name='download_link',
        ),
        migrations.RenameField(
            model_name='app',
            old_name='min_withdraw',
            new_name='withdraw',
        ),
        migrations.RenameField(
            model_name='app',
            old_name='image_url',
            new_name='icon',
        ),
        migrations.RemoveField(
            model_name='app',
            name='is_active',
        ),
        migrations.RemoveField(
            model_name='app',
            name='created_at',
        ),
    ]