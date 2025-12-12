# DreamHomeCDO Backend

## Folder Structure

```
backend/
├── app.py                    # Main Flask application
├── config.py                 # Configuration (database, Flask settings)
├── db.py                     # Database connection handlers
├── routes/                   # Route blueprints
│   ├── __init__.py
│   ├── auth_routes.py        # Authentication (login/logout)
│   ├── admin_routes.py       # Admin dashboard routes
│   ├── branch_routes.py      # Branch operations routes
│   └── user_routes.py        # Public user routes
├── models/                   # Database models (for future use)
│   └── __init__.py
├── templates/                # Jinja2 HTML templates
│   ├── base.html
│   ├── login.html
│   ├── admin_*.html
│   ├── branch_*.html
│   └── user_*.html
├── static/                   # Static files (CSS, JS, images)
│   └── style.css
├── test_db_connection.py     # Database connection test utility
└── setup_admin.py            # Admin user setup utility
```

## Running the Application

From the project root:
```bash
python run.py
```

Or from backend directory:
```bash
cd backend
python app.py
```

## Routes Structure

### Authentication Routes (`/`)
- `GET/POST /login` - Admin/Staff login
- `GET /logout` - Logout

### User Routes (`/user`)
- `GET/POST /user/register` - User registration
- `GET/POST /user/login` - User login
- `GET /user/home` - User dashboard (property listing)
- `GET /user/property/<id>` - Property details
- `GET /user/logout` - User logout

### Admin Routes (`/admin`)
- `GET /admin/dashboard` - Admin dashboard
- `GET/POST /admin/branches` - Branch management
- `GET/POST /admin/users` - User management

### Branch Routes (`/branch`)
- `GET /branch/dashboard` - Branch dashboard
- `GET /branch/properties` - List properties
- `GET/POST /branch/properties/add` - Add property
- `GET/POST /branch/properties/<id>/edit` - Edit property
- `POST /branch/properties/<id>/delete` - Delete property
- Similar routes for owners, customers, appointments, messages

## Configuration

Edit `config.py` or set environment variables:
- `DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_PORT`
- `SECRET_KEY`, `FLASK_DEBUG`

## Database Setup

1. Run: `python backend/test_db_connection.py`
2. Run: `python backend/setup_admin.py`

