from django.db import models
from django.contrib.auth.models import User

class Genre(models.Model):
    name = models.CharField(max_length=50, unique=True)
    def __str__(self): return self.name

class Language(models.Model):
    name = models.CharField(max_length=50, unique=True)
    def __str__(self): return self.name

class Movie(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    release_date = models.DateField()
    duration_minutes = models.PositiveIntegerField(default=120)
    price = models.DecimalField(max_digits=6, decimal_places=2, default=250.00)
    poster = models.ImageField(upload_to='posters/', blank=True, null=True)
    trailer_url = models.URLField(blank=True, null=True)
    genre = models.ManyToManyField(Genre, blank=True)
    language = models.ManyToManyField(Language, blank=True)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self): return self.title

    def get_embed_url(self):
        if not self.trailer_url: return ""
        if "watch?v=" in self.trailer_url:
            return self.trailer_url.replace("watch?v=", "embed/")
        if "youtu.be/" in self.trailer_url:
            return f"https://www.youtube.com/embed/{self.trailer_url.split('/')[-1]}"
        return self.trailer_url

    @property
    def available_seats(self):
        total = 100
        booked = sum(len(b.seats) for b in self.booking_set.all())
        return total - booked

class ShowTime(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='showtimes')
    date = models.DateField()
    time = models.TimeField()
    hall = models.CharField(max_length=50, default='Hall 1')
    def __str__(self): return f"{self.movie} | {self.date} {self.time}"

class Booking(models.Model):
    STATUS_CHOICES = [('confirmed','Confirmed'),('cancelled','Cancelled')]
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    showtime = models.ForeignKey(ShowTime, on_delete=models.SET_NULL, null=True, blank=True)
    seats = models.JSONField(default=list)
    total_price = models.DecimalField(max_digits=8, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='confirmed')
    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self): return f"{self.movie} - {self.user} - {self.booked_at.date()}"
    class Meta: ordering = ['-booked_at']
