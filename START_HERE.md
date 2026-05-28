# 🚀 START HERE - Trekking Management Application

## ✅ Application is Running!

Your Flask application is now running successfully on:

### 🌐 Access URL
**http://127.0.0.1:5001**

---

## 🔑 Login Credentials

### Admin Account (Full Access)
- **Email:** `admin@trek.com`
- **Password:** `admin123`

### Sample Staff Accounts (After running seed_data.py)
- **Email:** `rajesh@trek.com` / `priya@trek.com` / `amit@trek.com`
- **Password:** `staff123`

### Sample User Accounts (After running seed_data.py)
- **Email:** `arjun@example.com` / `sneha@example.com` / `vikram@example.com`
- **Password:** `user123`

---

## 📝 Quick Commands

### Start the Application
```bash
# Activate virtual environment
source venv/bin/activate

# Run the app
python app.py
```

### Add Sample Data (Optional)
```bash
# Make sure app is running first, then in a new terminal:
source venv/bin/activate
python seed_data.py
```

### Stop the Application
Press `CTRL+C` in the terminal where the app is running

---

## 🎯 What to Do Next

### 1. Login as Admin
1. Open http://127.0.0.1:5001 in your browser
2. Click "Login"
3. Use: `admin@trek.com` / `admin123`
4. Explore the admin dashboard

### 2. Create Your First Trek
1. Go to "Treks" in the navbar
2. Click "Add Trek" button
3. Fill in the details:
   - Name: "Himalayan Adventure"
   - Location: "Himachal Pradesh"
   - Difficulty: "Moderate"
   - Duration: 5 days
   - Available Slots: 20
   - Start Date: (pick a future date)
   - End Date: (5 days after start)
   - Price: 5000
   - Description: "Amazing trek through mountains"
4. Click "Add Trek"

### 3. Add a Staff Member
1. Go to "Staff" in the navbar
2. Click "Add Staff" button
3. Fill in details:
   - Name: "John Guide"
   - Email: "john@trek.com"
   - Phone: "9876543210"
   - Password: "staff123"
4. Click "Add Staff"

### 4. Assign Staff to Trek
1. Go to "Treks" page
2. Find your trek
3. Click the person icon (assign staff)
4. Select "John Guide"
5. Click "Assign"

### 5. Open Trek for Booking
1. Click edit icon on your trek
2. Change Status to "Open"
3. Click "Save Changes"

### 6. Test User Registration & Booking
1. Logout from admin
2. Click "Register"
3. Create a new user account
4. Login with your new account
5. Go to "Browse Treks"
6. Click on your trek
7. Click "Book Now"
8. View your booking in Dashboard

---

## 📚 Documentation Files

- **README.md** - Complete documentation
- **QUICKSTART.md** - Quick start guide
- **PROJECT_SUMMARY.md** - Project overview
- **TESTING_CHECKLIST.md** - 135 test cases
- **DEPLOYMENT.md** - Production deployment guide

---

## 🐛 Troubleshooting

### Port Already in Use
If you see "Address already in use", the app is already running or another service is using port 5001.

**Solution:**
```bash
# Find the process
lsof -i :5001

# Kill it
kill -9 <PID>

# Or change port in app.py (last line)
app.run(debug=True, port=5002)
```

### Module Not Found Error
Make sure virtual environment is activated:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Database Issues
Reset the database:
```bash
rm -rf instance/trekking.db
python app.py
```

---

## 🎨 Features to Explore

### As Admin:
- ✅ Dashboard with statistics
- ✅ Create/Edit/Delete treks
- ✅ Add/Manage staff
- ✅ Assign staff to treks
- ✅ View all users and bookings
- ✅ Blacklist users
- ✅ Search functionality

### As Staff:
- ✅ View assigned treks
- ✅ Update trek slots
- ✅ Change trek status
- ✅ View participant lists

### As User:
- ✅ Register and login
- ✅ Browse available treks
- ✅ Filter by difficulty/location
- ✅ Book treks
- ✅ Cancel bookings
- ✅ View booking history
- ✅ Edit profile

---

## 📊 Current Database Status

Run this to check database:
```bash
source venv/bin/activate
python3 -c "
from app import app, db
from models import User, Trek, Booking

with app.app_context():
    print(f'Users: {User.query.count()}')
    print(f'Treks: {Trek.query.count()}')
    print(f'Bookings: {Booking.query.count()}')
"
```

---

## 🎓 Project Structure

```
kito_mad1_treak/
├── app.py                    # Main application
├── models.py                 # Database models
├── config.py                 # Configuration
├── seed_data.py             # Sample data
├── requirements.txt         # Dependencies
├── instance/
│   └── trekking.db         # SQLite database
├── templates/               # HTML templates
│   ├── admin/              # Admin pages
│   ├── staff/              # Staff pages
│   └── user/               # User pages
└── venv/                   # Virtual environment
```

---

## ✅ Quick Test Checklist

- [ ] Application starts without errors
- [ ] Can access http://127.0.0.1:5001
- [ ] Can login as admin
- [ ] Can create a trek
- [ ] Can add staff
- [ ] Can assign staff to trek
- [ ] Can register as user
- [ ] Can book a trek
- [ ] Can view bookings

---

## 🎉 You're All Set!

The application is fully functional and ready to use. Open your browser and start exploring!

**URL:** http://127.0.0.1:5001

**Happy Trekking! 🏔️**
