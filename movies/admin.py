from django.contrib import admin
from .models import Movie, Genre, Language, Booking, ShowTime

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title', 'release_date', 'price', 'rating', 'is_featured', 'available_seats']
    list_filter = ['genre', 'language', 'is_featured']
    search_fields = ['title']
    list_editable = ['price', 'is_featured']
    filter_horizontal = ['genre', 'language']

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['movie', 'user', 'seats', 'total_price', 'status', 'booked_at']
    list_filter = ['status', 'booked_at']

admin.site.register(Genre)
admin.site.register(Language)
admin.site.register(ShowTime)
