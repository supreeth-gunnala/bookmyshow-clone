# 🎬 BookMyShow Clone

A full-stack movie ticket booking web application built with Django — advanced version with search, seat selection, booking management, trailer playback, and a polished dark-themed UI.

![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python)
![Django](https://img.shields.io/badge/Django-4.2-green?style=flat-square&logo=django)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue?style=flat-square&logo=sqlite)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

---

## ✨ Features

- 🎬 **Movie Listings** — Browse movies with poster, rating, genre, language, duration
- 🔍 **Search** — Search movies by title or description
- 🎯 **Filter** — Filter by genre or language
- 🪑 **Interactive Seat Picker** — Visual 10×10 seat grid with real-time availability
- ▶️ **Trailer Playback** — Embedded YouTube trailers via modal popup
- 👤 **User Authentication** — Register, login, logout with session management
- 📋 **My Bookings** — View booking history, seat details, cancel bookings
- ✅ **Booking Confirmation** — Detailed ticket view after booking
- 🛡 **Admin Dashboard** — Manage movies, genres, languages, bookings
- 📱 **Responsive Design** — Works on mobile, tablet, and desktop

---

## 🛠 Tech Stack

| Layer     | Technology                    |
|-----------|-------------------------------|
| Backend   | Python 3.11, Django 4.2       |
| Database  | SQLite (dev) / PostgreSQL (prod) |
| Auth      | Django Authentication System  |
| Frontend  | HTML5, CSS3, Vanilla JS       |
| Static    | WhiteNoise                    |
| Server    | Gunicorn                      |

---

## 🚀 Getting Started

```bash
# 1. Clone
git clone https://github.com/supreeth-gunnala/bookmyshow.git
cd bookmyshow

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env

# 5. Run migrations
python manage.py migrate

# 6. Create superuser
python manage.py createsuperuser

# 7. Start server
python manage.py runserver
```

Open `http://127.0.0.1:8000` — then go to `/admin` to add movies.

---

## 🗂 Project Structure

```
bookmyshow/
├── bookmyshow/               # Django project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── movies/                   # Core app
│   ├── models.py             # Movie, Genre, Language, ShowTime, Booking
│   ├── views.py              # Home, detail, book, success, cancel, search
│   ├── urls.py
│   └── templates/movies/
│       ├── home.html         # Movie grid with filters
│       ├── detail.html       # Movie detail + seat picker
│       ├── success.html      # Booking confirmation
│       ├── my_bookings.html  # Booking history
│       └── search.html       # Search results
├── users/                    # Auth app
│   ├── views.py
│   ├── forms.py
│   └── templates/users/
├── static/                   # CSS, JS
├── templates/                # Base template
├── manage.py
└── requirements.txt
```

---

## 🔮 Roadmap

- [ ] Razorpay payment gateway integration
- [ ] Email confirmation on booking
- [ ] Multiple showtimes per movie
- [ ] REST API with Django REST Framework
- [ ] Deploy to Railway / Render

---

## 📄 License

[MIT](LICENSE)

---

## 👤 Author

**G Supreeth Reddy**  
[GitHub](https://github.com/supreeth-gunnala) · [LinkedIn](https://www.linkedin.com/in/gunnala-supreeth-reddy) · [Email](mailto:supreethreddygunnala@gmail.com)
