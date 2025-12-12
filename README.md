# DreamHomeCDO - Real Estate Management System

A Flask-based web application for managing real estate properties, customers, appointments, and transactions across multiple branches in Cagayan de Oro.

## 📋 Table of Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Database Setup](#database-setup)
- [Running the Application](#running-the-application)
- [User Roles](#user-roles)
- [API Routes](#api-routes)
- [Development](#development)

## ✨ Features

### Admin Features
- Dashboard with system statistics
- Branch management (CRUD operations)
- Employee/Staff user management
- System-wide oversight

### Branch Operations (Manager/Staff)
- Property management (listings, details, status)
- Property owner management
- Customer management
- Appointment scheduling and tracking
- Message communication system

### Public User Features
- Browse available properties
- View property details
- User registration and authentication
- Property search (future enhancement)

## 🛠 Technology Stack

- **Backend**: Flask 3.1.2
- **Database**: MySQL/MariaDB
- **Authentication**: Werkzeug password hashing
- **Templates**: Jinja2
- **Python**: 3.8+

## 📁 Project Structure

```
DreamHomeCDO/
├── backend/                  # Backend application
│   ├── app.py               # Main Flask application
│   ├── config.py            # Configuration settings
│   ├── db.py                # Database connections
│   ├── routes/              # Route blueprints
│   │   ├── auth_routes.py   # Authentication routes
│   │   ├── admin_routes.py  # Admin routes
│   │   ├── branch_routes.py # Branch operations
│   │   └── user_routes.py   # Public user routes
│   ├── models/              # Database models (future)
│   ├── templates/           # HTML templates
│   └── static/              # CSS, JS, images
├── Databases/               # Database schemas
│   ├── dreamhome_main.sql           # Main database
│   ├── dreamhome_pueblo.sql         # Pueblo branch
│   ├── dreamhome_lapasan.sql        # Lapasan branch
│   ├── dreamhome_main_planetscale.sql      # PlanetScale version
│   └── dreamhome_branch_planetscale.sql    # PlanetScale branch
├── requirements.txt         # Python dependencies
├── run.py                  # Application entry point
└── README.md               # This file
```

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- MySQL 5.7+ or MariaDB 10.3+
- pip (Python package manager)

### Step 1: Clone/Download Project

```bash
cd DreamHomeCDO
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: MySQL Setup

1. **Install MySQL** (if not installed)
   - Download from: https://dev.mysql.com/downloads/installer/
   - Or use XAMPP/WAMP which includes MySQL

2. **Fix Port Conflicts** (if needed)
   - Default port: 3306
   - If port is in use, edit MySQL config file:
     - Windows: `C:\ProgramData\MySQL\MySQL Server X.X\my.ini`
     - Change `port=3306` to `port=3307`
   - Restart MySQL service

3. **Set MySQL Root Password** (if needed)
   ```bash
   mysql -u root -p
   ALTER USER 'root'@'localhost' IDENTIFIED BY 'your_password';
   ```

## ⚙️ Configuration

### Step 1: Create `.env` File

Create a `.env` file in the project root:

```env
# Database Configuration
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=dreamhome_main
DB_PUEBLO_NAME=dreamhome_pueblo
DB_LAPASAN_NAME=dreamhome_lapasan

# Flask Configuration
SECRET_KEY=generate-a-secure-random-key-here-minimum-32-characters
FLASK_DEBUG=False
SESSION_LIFETIME_HOURS=4
```

**Generate Secret Key:**
```python
import secrets
print(secrets.token_hex(32))
```

### Step 2: Test Database Connection

```bash
python backend/test_db_connection.py
```

This will verify:
- MySQL connection
- Database credentials
- All required databases exist

## 🗄️ Database Setup

### Step 1: Create Databases

```bash
mysql -u root -p
```

```sql
CREATE DATABASE IF NOT EXISTS dreamhome_main;
CREATE DATABASE IF NOT EXISTS dreamhome_pueblo;
CREATE DATABASE IF NOT EXISTS dreamhome_lapasan;
EXIT;
```

### Step 2: Import Database Schemas

**For Standard MySQL:**
```bash
# Main database
mysql -u root -p dreamhome_main < Databases/dreamhome_main.sql

# Branch databases
mysql -u root -p dreamhome_pueblo < Databases/dreamhome_pueblo.sql
mysql -u root -p dreamhome_lapasan < Databases/dreamhome_lapasan.sql
```

**For PlanetScale (Cloud):**
```bash
# Use the planetscale.sql files instead
mysql -u root -p dreamhome_main < Databases/dreamhome_main_planetscale.sql
```

### Step 3: Set Up Admin User

```bash
python backend/setup_admin.py
```

Follow the prompts to create your admin account.

## ▶️ Running the Application

### Development Mode

From project root:
```bash
python run.py
```

Or:
```bash
cd backend
python app.py
```

The application will start at: `http://localhost:5000`

### Production Mode

1. Set `FLASK_DEBUG=False` in `.env`
2. Use a production WSGI server:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 backend.app:app
   ```

## 👥 User Roles

### Admin
- **Access**: Full system access
- **Features**: Manage branches, manage employees, system dashboard
- **Login**: `/login` → `admin@gmail.com` (default, change password!)

### Manager/Staff
- **Access**: Branch-level operations
- **Features**: Manage properties, owners, customers, appointments, messages
- **Login**: `/login` → Assigned branch access

### Public Users
- **Access**: Property browsing
- **Features**: Register, login, browse properties, view details
- **Registration**: `/user/register`

## 🛣️ API Routes

### Authentication
- `GET/POST /login` - Admin/Staff login
- `GET /logout` - Logout

### User Routes
- `GET/POST /user/register` - User registration
- `GET/POST /user/login` - User login
- `GET /user/home` - Browse properties
- `GET /user/property/<id>` - Property details

### Admin Routes
- `GET /admin/dashboard` - Admin dashboard
- `GET/POST /admin/branches` - Branch management
- `GET/POST /admin/users` - User management

### Branch Routes
- `GET /branch/dashboard` - Branch dashboard
- `GET /branch/properties` - List properties
- `GET/POST /branch/properties/add` - Add property
- `GET/POST /branch/properties/<id>/edit` - Edit property
- `POST /branch/properties/<id>/delete` - Delete property
- Similar routes for: owners, customers, appointments, messages

## 🔒 Security Features

- ✅ Password hashing with Werkzeug
- ✅ Secure session cookies (HttpOnly, SameSite)
- ✅ Environment variable configuration
- ✅ SQL injection protection (parameterized queries)
- ⚠️ CSRF protection (recommended for production)

## 🧪 Development

### Testing Database Connection

```bash
python backend/test_db_connection.py
```

### Setting Up Admin User

```bash
python backend/setup_admin.py
```

### Database Schemas

The application uses a multi-database architecture:

1. **Main Database** (`dreamhome_main`)
   - Branch management
   - Employee/Admin accounts
   - Public users
   - Transactions
   - Events

2. **Branch Databases** (`dreamhome_pueblo`, `dreamhome_lapasan`)
   - Properties
   - Property owners
   - Customers
   - Appointments
   - Messages

### Database Files

- `dreamhome_main.sql` - Main database schema
- `dreamhome_pueblo.sql` - Pueblo branch schema
- `dreamhome_lapasan.sql` - Lapasan branch schema
- `*_planetscale.sql` - PlanetScale-compatible versions (no foreign keys)

## 📝 Troubleshooting

### Port Conflict Error
- Check what's using the port: `netstat -ano | findstr :3306`
- Change MySQL port in configuration
- Update `DB_PORT` in `.env`

### Connection Refused
- Verify MySQL service is running
- Check firewall settings
- Verify credentials in `.env`

### Import Errors
- Check SQL syntax compatibility
- Verify database exists before importing
- Check file encoding (should be UTF-8)

### Module Not Found
```bash
pip install -r requirements.txt --upgrade
```

## 🔄 Future Enhancements

- [ ] Property image upload
- [ ] Advanced property search and filters
- [ ] Email notifications
- [ ] Payment processing integration
- [ ] Mobile-responsive improvements
- [ ] API documentation
- [ ] Unit tests
- [ ] CSRF protection
- [ ] Rate limiting

## 📄 License

This project is proprietary software.

## 👤 Support

For issues or questions, contact the development team.

---

**Note**: Remember to change default admin password after first login!

