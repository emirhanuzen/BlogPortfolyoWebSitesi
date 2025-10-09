from django.db import migrations

def update_post_status(apps, schema_editor):
    Post = apps.get_model('blog', 'Post')
    Post.objects.all().update(status='published')

class Migration(migrations.Migration):
    dependencies = [
        ('blog', '0008_remove_post_is_published_post_status'),
    ]

    operations = [
        migrations.RunPython(update_post_status),
    ] 