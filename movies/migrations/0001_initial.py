from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name='Genre', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
            ('name', models.CharField(max_length=50, unique=True)),
        ]),
        migrations.CreateModel(name='Language', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
            ('name', models.CharField(max_length=50, unique=True)),
        ]),
        migrations.CreateModel(name='Movie', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
            ('title', models.CharField(max_length=200)),
            ('description', models.TextField(blank=True)),
            ('release_date', models.DateField()),
            ('duration_minutes', models.PositiveIntegerField(default=120)),
            ('price', models.DecimalField(decimal_places=2, default=250.0, max_digits=6)),
            ('poster', models.ImageField(blank=True, null=True, upload_to='posters/')),
            ('trailer_url', models.URLField(blank=True, null=True)),
            ('rating', models.DecimalField(decimal_places=1, default=0.0, max_digits=3)),
            ('is_featured', models.BooleanField(default=False)),
            ('created_at', models.DateTimeField(auto_now_add=True)),
            ('genre', models.ManyToManyField(blank=True, to='movies.genre')),
            ('language', models.ManyToManyField(blank=True, to='movies.language')),
        ]),
        migrations.CreateModel(name='ShowTime', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
            ('date', models.DateField()),
            ('time', models.TimeField()),
            ('hall', models.CharField(default='Hall 1', max_length=50)),
            ('movie', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='showtimes', to='movies.movie')),
        ]),
        migrations.CreateModel(name='Booking', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False)),
            ('seats', models.JSONField(default=list)),
            ('total_price', models.DecimalField(decimal_places=2, max_digits=8)),
            ('status', models.CharField(choices=[('confirmed','Confirmed'),('cancelled','Cancelled')], default='confirmed', max_length=20)),
            ('booked_at', models.DateTimeField(auto_now_add=True)),
            ('movie', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='movies.movie')),
            ('showtime', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to='movies.showtime')),
            ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
        ], options={'ordering': ['-booked_at']}),
    ]
