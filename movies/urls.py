from django.urls import path
from . import views
app_name = 'movies'
urlpatterns = [
    path('', views.home, name='home'),
    path('movie/<int:pk>/', views.movie_detail, name='detail'),
    path('movie/<int:pk>/book/', views.book_tickets, name='book'),
    path('booking/<int:pk>/success/', views.booking_success, name='success'),
    path('booking/<int:pk>/cancel/', views.cancel_booking, name='cancel'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('search/', views.search, name='search'),
]
