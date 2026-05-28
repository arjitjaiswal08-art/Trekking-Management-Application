# Quick Start Guide - Trekking Management Application

## 🚀 Getting Started in 3 Steps

### Step 1: Install Dependencies
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python app.py
```

Or use the provided script:
```bash
chmod +x run.sh
./run.sh
```

### Step 3: Access the Application
Open your browser and go to: **http://127.0.0.1:5001**

**Note:** Using port 5001 to avoid conflicts with macOS AirPlay Receiver.

---

## 🔑 Default Login Credentials

### Admin Account
- **Email**: `admin@trek.com`
- **Password**: `admin123`

---

## 📋 Testing the Application

### As Admin:
1. Login with admin credentials
2. Go to **Treks** → Click **Add Trek**
3. Fill in trek details:
   - Name: "Himalayan Adventure"
   - Location: "Himachal Pradesh"
   - Difficulty: "Moderate"
   - Duration: 5 days
   - Available Slots: 20
   - Start Date: (any future date)
   - End Date: (5 days after start date)
   - Price: 5000
   - Description: "An amazing trek through the Himalayas"
4. Go to **Staff** → Click **Add Staff**
   - Name: "John Guide"
   - Email: "john@trek.com"
   - Phone: "9876543210"
   - Password: "staff123"
5. Go back to **Treks** → Click assign icon → Select John Guide
6. Edit the trek → Change status to **"Open"**

### As User:
1. Logout from admin
2. Click **Register** → Create a new user account
3. Login with your new credentials
4. Go to **Browse Treks**
5. Click on "Himalayan Adventure" → **Book Now**
6. View your booking in **Dashboard**

### As Staff:
1. Logout from user account
2. Login with staff credentials (john@trek.com / staff123)
3. View assigned treks
4. Click **View Details** on a trek
5. Update slots or status
6. View participant list

---

## 🎯 Key Features to Test

### Admin Features:
- ✅ Create/Edit/Delete Treks
- ✅ Add/Remove Staff
- ✅ Assign Staff to Treks
- ✅ View All Bookings
- ✅ Search Users/Staff/Treks
- ✅ Blacklist Users/Staff

### Staff Features:
- ✅ View Assigned Treks
- ✅ Update Trek Slots
- ✅ Change Trek Status
- ✅ View Participant Lists

### User Features:
- ✅ Register/Login
- ✅ Browse Treks
- ✅ Filter by Difficulty/Location
- ✅ Book Treks
- ✅ Cancel Bookings
- ✅ View Booking History
- ✅ Edit Profile

---

## 🔒 Security Features

- ✅ Password hashing (Werkzeug)
- ✅ Role-based access control
- ✅ Session management (Flask-Login)
- ✅ Prevents overbooking
- ✅ Prevents duplicate bookings
- ✅ SQL injection prevention (SQLAlchemy ORM)

---

## 📊 Database Schema

The application automatically creates these tables:

1. **users** - Stores admin, staff, and user accounts
2. **treks** - Stores trek information
3. **bookings** - Stores user bookings
4. **staff** - Additional staff information (optional)

Database location: `instance/trekking.db`

---

## 🛠️ Troubleshooting

### Port Already in Use
If port 5000 is already in use, modify `app.py`:
```python
if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5001)  # Change port here
```

### Database Issues
Delete the database and restart:
```bash
rm -rf instance/trekking.db
python app.py
```

### Module Not Found
Make sure virtual environment is activated:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

---

## 📱 Responsive Design

The application is fully responsive and works on:
- 💻 Desktop
- 📱 Tablet
- 📱 Mobile

---

## 🎨 UI Features

- Clean and modern Bootstrap 5 design
- Color-coded difficulty badges (Easy/Moderate/Hard)
- Status indicators for treks and bookings
- Intuitive navigation
- Flash messages for user feedback
- Modal dialogs for forms
- Responsive tables

---

## 📝 Sample Data

After setting up, you can create sample treks:

1. **Easy Trek**: Valley Walk (2 days, ₹2000)
2. **Moderate Trek**: Mountain Trail (5 days, ₹5000)
3. **Hard Trek**: Peak Expedition (10 days, ₹15000)

---

## 🚫 Validation Rules

- Users cannot book the same trek twice
- Bookings only allowed when trek status is "Open"
- Cannot book if no slots available
- Staff can only manage assigned treks
- Admin cannot be deleted
- Cannot delete treks with existing bookings

---

## 📞 Support

For issues or questions, refer to the main README.md file.

---

**Happy Trekking! 🏔️**
