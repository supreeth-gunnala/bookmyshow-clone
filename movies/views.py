from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Movie, Booking, Genre, Language

def home(request):
    movies = Movie.objects.all().prefetch_related('genre', 'language')
    featured = movies.filter(is_featured=True)
    genres = Genre.objects.all()
    genre_filter = request.GET.get('genre')
    lang_filter = request.GET.get('lang')
    if genre_filter:
        movies = movies.filter(genre__name=genre_filter)
    if lang_filter:
        movies = movies.filter(language__name=lang_filter)
    return render(request, 'movies/home.html', {
        'movies': movies, 'featured': featured,
        'genres': genres, 'languages': Language.objects.all(),
        'genre_filter': genre_filter, 'lang_filter': lang_filter,
    })

def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    booked_seats = set()
    for b in Booking.objects.filter(movie=movie, status='confirmed'):
        booked_seats.update(b.seats)
    rows = "ABCDEFGHIJ"
    seat_layout = [[{'name': f"{r}{c}", 'occupied': f"{r}{c}" in booked_seats} for c in range(1,11)] for r in rows]
    return render(request, 'movies/detail.html', {
        'movie': movie, 'seat_layout': seat_layout,
        'booked_count': len(booked_seats),
    })

@login_required
def book_tickets(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if request.method != 'POST':
        return redirect('movies:detail', pk=pk)
    seats_raw = request.POST.get('seats', '')
    selected = [s for s in seats_raw.split(',') if s.strip()]
    if not selected:
        messages.error(request, 'Please select at least one seat.')
        return redirect('movies:detail', pk=pk)
    booked = set()
    for b in Booking.objects.filter(movie=movie, status='confirmed'):
        booked.update(b.seats)
    conflict = set(selected) & booked
    if conflict:
        messages.error(request, f"Seats {', '.join(conflict)} are already booked. Please choose others.")
        return redirect('movies:detail', pk=pk)
    booking = Booking.objects.create(
        movie=movie, user=request.user, seats=selected,
        total_price=len(selected) * movie.price
    )
    messages.success(request, 'Booking confirmed!')
    return redirect('movies:success', pk=booking.pk)

@login_required
def booking_success(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    return render(request, 'movies/success.html', {'booking': booking})

@login_required
def cancel_booking(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    if request.method == 'POST':
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, 'Booking cancelled.')
    return redirect('movies:my_bookings')

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).select_related('movie')
    return render(request, 'movies/my_bookings.html', {'bookings': bookings})

def search(request):
    q = request.GET.get('q', '')
    movies = Movie.objects.filter(Q(title__icontains=q) | Q(description__icontains=q)) if q else Movie.objects.none()
    return render(request, 'movies/search.html', {'movies': movies, 'query': q})
