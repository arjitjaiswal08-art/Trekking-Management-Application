# Trekking Management Application

A comprehensive web application for managing trekking activities, built with Flask, SQLite, and Bootstrap.

## Features

### Admin Features
- Dashboard with statistics (total treks, users, staff, bookings)
- Create, edit, and delete treks
- Add and manage trek staff
- Assign staff to specific treks
- View and manage all users
- Blacklist/activate users and staff
- View all bookings
- Search functionality for treks, staff, and users

### Trek Staff Features
- View assigned treks
- Update trek details (available slots, status)
- View list of registered participants
- Mark trek status (Open/Closed/Completed)

### User (Trekker) Features
- Self-registration and login
- Browse available treks
- Search and filter treks by difficulty and location
- View trek details
- Book treks
- View booking history
- Cancel bookings
- Edit profile

## Technology Stack

- **Backend**: Flask 2.3.3
- **Database**: SQLite (programmatically created)
- **Frontend**: Jinja2, HTML5, CSS3, Bootstrap 5.3.0
- **Authentication**: Flask-Login
- **ORM**: Flask-SQLAlchemy

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run the Application

```bash
python app.py
```

The application will:
1. Create the SQLite database (`trekking.db`)
2. Create all necessary tables
3. Create a default admin account
4. Start the Flask development server on `http://127.0.0.1:5001`

### Step 3: Access the Application

Open your web browser and navigate to: `http://127.0.0.1:5001`

**Note:** Using port 5001 to avoid conflicts with macOS AirPlay Receiver on port 5000.

## Default Credentials

### Admin Account
- **Email**: admin@trek.com
- **Password**: admin123

## Database Schema

### Users Table
- id (Primary Key)
- name
- email (Unique)
- password (Hashed)
- phone
- role (admin/staff/user)
- is_active (Boolean)
- created_at

### Treks Table
- id (Primary Key)
- name
- location
- difficulty (Easy/Moderate/Hard)
- duration (in days)
- available_slots
- total_slots
- start_date
- end_date
- description
- price
- status (Pending/Approved/Open/Closed/Completed)
- assigned_staff_id (Foreign Key)
- created_at

### Bookings Table
- id (Primary Key)
- user_id (Foreign Key)
- trek_id (Foreign Key)
- booking_date
- status (Booked/Cancelled/Completed)

## Application Flow

1. **Admin Login** → Manage treks, staff, and users
2. **Staff Login** → View assigned treks and manage participants
3. **User Registration** → Browse treks → Book treks → View bookings

## Key Functionalities

### Role-Based Access Control
- Decorators ensure users can only access features appropriate to their role
- Admin has full system access
- Staff can only manage assigned treks
- Users can only book and view their own bookings

### Booking System
- Prevents overbooking (checks available slots)
- Only allows booking when trek status is "Open"
- Prevents duplicate bookings by same user
- Allows cancellation of active bookings

### Search & Filter
- Admin can search treks, staff, and users by name/email
- Users can filter treks by difficulty and location
- Real-time search functionality

## Security Features

- Password hashing using Werkzeug
- Session-based authentication with Flask-Login
- Role-based access control
- CSRF protection (Flask default)
- SQL injection prevention (SQLAlchemy ORM)

## Project Structure

```
trekking-management/
├── app.py                 # Main application file
├── models.py              # Database models
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── trekking.db           # SQLite database (created on first run)
└── templates/            # HTML templates
    ├── base.html         # Base template
    ├── index.html        # Landing page
    ├── login.html        # Login page
    ├── register.html     # Registration page
    ├── admin/            # Admin templates
    │   ├── dashboard.html
    │   ├── treks.html
    │   ├── staff.html
    │   ├── users.html
    │   └── bookings.html
    ├── staff/            # Staff templates
    │   ├── dashboard.html
    │   └── trek_detail.html
    └── user/             # User templates
        ├── dashboard.html
        ├── treks.html
        ├── trek_detail.html
        └── profile.html
```

## Usage Guide

### For Admin
1. Login with admin credentials
2. Add treks from the "Treks" page
3. Add staff members from the "Staff" page
4. Assign staff to treks
5. Approve treks and set status to "Open"
6. Monitor bookings and user activity

### For Staff
1. Login with credentials provided by admin
2. View assigned treks on dashboard
3. Update trek slots and status
4. View participant lists
5. Mark treks as completed

### For Users
1. Register a new account
2. Browse available treks
3. Filter by difficulty or location
4. View trek details
5. Book desired treks
6. Manage bookings from dashboard

## Notes

- The database is created programmatically on first run
- Admin account is automatically created if it doesn't exist
- All dates are stored in UTC
- Bootstrap 5.3.0 is loaded from CDN
- No JavaScript is required for core functionality

## Future Enhancements

- Email notifications for bookings
- Payment gateway integration
- Trek reviews and ratings
- Photo gallery for treks
- Weather information integration
- Export reports to PDF/Excel
- Multi-language support

## License

This project is created for educational purposes.
