# Testing Checklist - Trekking Management Application

## 🧪 Complete Testing Guide

Use this checklist to verify all features are working correctly.

---

## 1️⃣ Initial Setup Testing

### Database Creation
- [ ] Run `python app.py`
- [ ] Verify `instance/trekking.db` is created
- [ ] Verify admin user is created
- [ ] Check console message: "Admin created: admin@trek.com / admin123"

### Sample Data
- [ ] Run `python seed_data.py`
- [ ] Verify 3 staff members created
- [ ] Verify 3 sample users created
- [ ] Verify 8 treks created
- [ ] Verify 4 bookings created

---

## 2️⃣ Authentication Testing

### Login
- [ ] Access http://127.0.0.1:5000
- [ ] Click "Login"
- [ ] Test invalid credentials (should show error)
- [ ] Login with admin@trek.com / admin123 (should succeed)
- [ ] Verify redirect to admin dashboard

### Registration
- [ ] Click "Register"
- [ ] Fill in all fields
- [ ] Test duplicate email (should show error)
- [ ] Register new user successfully
- [ ] Verify redirect to login page
- [ ] Login with new credentials

### Logout
- [ ] Click on username dropdown
- [ ] Click "Logout"
- [ ] Verify redirect to home page
- [ ] Verify cannot access protected pages

---

## 3️⃣ Admin Features Testing

### Dashboard
- [ ] Login as admin
- [ ] Verify statistics cards display:
  - [ ] Total Treks count
  - [ ] Total Users count
  - [ ] Total Staff count
  - [ ] Total Bookings count
- [ ] Verify recent treks table
- [ ] Verify recent bookings table

### Trek Management
- [ ] Navigate to "Treks" page
- [ ] Click "Add Trek" button
- [ ] Fill in trek details:
  - [ ] Name: "Test Trek"
  - [ ] Location: "Test Location"
  - [ ] Difficulty: "Moderate"
  - [ ] Duration: 5
  - [ ] Available Slots: 10
  - [ ] Start Date: (future date)
  - [ ] End Date: (after start date)
  - [ ] Price: 5000
  - [ ] Description: "Test description"
- [ ] Submit form
- [ ] Verify success message
- [ ] Verify trek appears in list
- [ ] Click edit icon on trek
- [ ] Modify trek details
- [ ] Save changes
- [ ] Verify changes reflected
- [ ] Search for trek by name
- [ ] Verify search results
- [ ] Try to delete trek with bookings (should fail)
- [ ] Delete trek without bookings (should succeed)

### Staff Management
- [ ] Navigate to "Staff" page
- [ ] Click "Add Staff" button
- [ ] Fill in staff details:
  - [ ] Name: "Test Staff"
  - [ ] Email: "teststaff@trek.com"
  - [ ] Phone: "9999999999"
  - [ ] Password: "test123"
- [ ] Submit form
- [ ] Verify success message
- [ ] Verify staff appears in list
- [ ] Search for staff by name
- [ ] Click "Deactivate" button
- [ ] Verify status changes to "Inactive"
- [ ] Click "Activate" button
- [ ] Verify status changes to "Active"

### Staff Assignment
- [ ] Go to "Treks" page
- [ ] Click assign icon on a trek
- [ ] Select a staff member
- [ ] Submit assignment
- [ ] Verify staff name appears in trek list
- [ ] Unassign staff (select "-- Unassign Staff --")
- [ ] Verify staff removed

### User Management
- [ ] Navigate to "Users" page
- [ ] Verify all users listed
- [ ] Search for user by name
- [ ] Click "Blacklist" button
- [ ] Verify status changes to "Blacklisted"
- [ ] Try to login as blacklisted user (should fail)
- [ ] Activate user again
- [ ] Verify user can login

### Bookings View
- [ ] Navigate to "Bookings" page
- [ ] Verify all bookings listed
- [ ] Check booking details:
  - [ ] User name
  - [ ] Trek name
  - [ ] Booking date
  - [ ] Status

---

## 4️⃣ Staff Features Testing

### Login as Staff
- [ ] Logout from admin
- [ ] Login with rajesh@trek.com / staff123
- [ ] Verify redirect to staff dashboard

### Staff Dashboard
- [ ] Verify "Assigned Treks" count
- [ ] Verify "Total Participants" count
- [ ] Verify assigned treks cards display
- [ ] Click "View Details" on a trek

### Trek Management
- [ ] On trek detail page, verify:
  - [ ] Trek information displayed
  - [ ] Participant list shown
  - [ ] Update form available
- [ ] Update available slots
- [ ] Change trek status to "Closed"
- [ ] Submit changes
- [ ] Verify success message
- [ ] Verify changes reflected
- [ ] Try to access unassigned trek URL directly (should fail)

---

## 5️⃣ User Features Testing

### Login as User
- [ ] Logout from staff
- [ ] Login with arjun@example.com / user123
- [ ] Verify redirect to user dashboard

### User Dashboard
- [ ] Verify "My Bookings" count
- [ ] Verify "Available Treks" count
- [ ] Verify bookings table displays
- [ ] Verify available treks cards display
- [ ] Click "Browse All Treks"

### Browse Treks
- [ ] Verify all open treks displayed
- [ ] Test search by name
- [ ] Test filter by difficulty
- [ ] Test filter by location
- [ ] Test combined filters
- [ ] Click "View Details" on a trek

### Trek Booking
- [ ] On trek detail page, verify:
  - [ ] Trek information displayed
  - [ ] Assigned guide shown
  - [ ] Booking form available
- [ ] Click "Book Now"
- [ ] Confirm booking
- [ ] Verify success message
- [ ] Verify redirect to dashboard
- [ ] Verify booking appears in "My Bookings"
- [ ] Try to book same trek again (should fail)
- [ ] Try to book closed trek (should fail)

### Booking Management
- [ ] Go to dashboard
- [ ] Find a booked trek
- [ ] Click "Cancel" button
- [ ] Confirm cancellation
- [ ] Verify status changes to "Cancelled"
- [ ] Verify trek slots increased

### Profile Management
- [ ] Navigate to "Profile" page
- [ ] Update name
- [ ] Update phone number
- [ ] Change password
- [ ] Submit changes
- [ ] Verify success message
- [ ] Logout and login with new password
- [ ] Verify login successful

---

## 6️⃣ Validation Testing

### Booking Validations
- [ ] Try to book trek with status "Pending" (should fail)
- [ ] Try to book trek with status "Closed" (should fail)
- [ ] Try to book trek with 0 available slots (should fail)
- [ ] Try to book same trek twice (should fail)
- [ ] Book trek successfully when status is "Open" and slots available

### Access Control
- [ ] As user, try to access `/admin/dashboard` (should fail)
- [ ] As user, try to access `/staff/dashboard` (should fail)
- [ ] As staff, try to access `/admin/dashboard` (should fail)
- [ ] As staff, try to access `/user/dashboard` (should fail)
- [ ] As admin, verify access to all pages

### Form Validations
- [ ] Try to register with existing email (should fail)
- [ ] Try to add staff with existing email (should fail)
- [ ] Try to create trek with end date before start date (HTML5 validation)
- [ ] Try to submit forms with empty required fields (should fail)
- [ ] Try to set negative slots (should fail)

### Data Integrity
- [ ] Book a trek
- [ ] Verify available slots decreased
- [ ] Cancel booking
- [ ] Verify available slots increased
- [ ] Delete trek with bookings (should fail)
- [ ] Delete trek without bookings (should succeed)

---

## 7️⃣ Search & Filter Testing

### Admin Search
- [ ] Search treks by name
- [ ] Search treks by location
- [ ] Search staff by name
- [ ] Search staff by email
- [ ] Search users by name
- [ ] Search users by email
- [ ] Test partial matches
- [ ] Test case-insensitive search

### User Filters
- [ ] Filter treks by "Easy" difficulty
- [ ] Filter treks by "Moderate" difficulty
- [ ] Filter treks by "Hard" difficulty
- [ ] Filter treks by location
- [ ] Search treks by name
- [ ] Combine multiple filters
- [ ] Clear filters

---

## 8️⃣ UI/UX Testing

### Responsive Design
- [ ] Test on desktop (1920x1080)
- [ ] Test on tablet (768x1024)
- [ ] Test on mobile (375x667)
- [ ] Verify navigation menu collapses on mobile
- [ ] Verify tables are scrollable on mobile
- [ ] Verify cards stack properly on mobile

### Visual Elements
- [ ] Verify difficulty badges:
  - [ ] Easy = Green
  - [ ] Moderate = Yellow
  - [ ] Hard = Red
- [ ] Verify status badges display correctly
- [ ] Verify icons display properly
- [ ] Verify flash messages appear and dismiss
- [ ] Verify modal dialogs open and close

### Navigation
- [ ] Test all navbar links
- [ ] Test breadcrumb navigation
- [ ] Test back buttons
- [ ] Test dropdown menus
- [ ] Verify active page highlighting

---

## 9️⃣ Edge Cases Testing

### Boundary Conditions
- [ ] Create trek with 0 slots
- [ ] Create trek with 1000 slots
- [ ] Create trek with 1 day duration
- [ ] Create trek with 365 days duration
- [ ] Book last available slot
- [ ] Cancel booking when trek is full

### Concurrent Actions
- [ ] Two users try to book last slot simultaneously
- [ ] Admin deletes trek while user viewing it
- [ ] Staff updates trek while admin editing it
- [ ] User cancels booking while staff viewing participants

### Data Limits
- [ ] Create trek with very long name (255 chars)
- [ ] Create trek with very long description (1000+ chars)
- [ ] Register user with long name
- [ ] Test special characters in names

---

## 🔟 Security Testing

### Authentication
- [ ] Access protected pages without login (should redirect)
- [ ] Try to access other user's bookings (should fail)
- [ ] Try to access other staff's treks (should fail)
- [ ] Verify session expires after logout

### Authorization
- [ ] User cannot access admin routes
- [ ] User cannot access staff routes
- [ ] Staff cannot access admin routes
- [ ] Staff cannot access user routes
- [ ] Verify role-based decorators work

### Password Security
- [ ] Verify passwords are hashed in database
- [ ] Verify password change works
- [ ] Verify old password cannot be used after change

---

## ✅ Final Verification

### Database
- [ ] Verify database file exists at `instance/trekking.db`
- [ ] Verify all tables created
- [ ] Verify relationships work correctly
- [ ] Verify foreign keys enforced

### Application
- [ ] No console errors
- [ ] No broken links
- [ ] All images load
- [ ] All forms submit correctly
- [ ] All validations work
- [ ] All flash messages display

### Documentation
- [ ] README.md is complete
- [ ] QUICKSTART.md is accurate
- [ ] PROJECT_SUMMARY.md is up to date
- [ ] All credentials documented

---

## 📊 Test Results Summary

| Category | Total Tests | Passed | Failed |
|----------|-------------|--------|--------|
| Setup | 5 | ☐ | ☐ |
| Authentication | 8 | ☐ | ☐ |
| Admin Features | 30 | ☐ | ☐ |
| Staff Features | 12 | ☐ | ☐ |
| User Features | 20 | ☐ | ☐ |
| Validations | 15 | ☐ | ☐ |
| Search & Filter | 12 | ☐ | ☐ |
| UI/UX | 15 | ☐ | ☐ |
| Edge Cases | 10 | ☐ | ☐ |
| Security | 8 | ☐ | ☐ |
| **TOTAL** | **135** | **☐** | **☐** |

---

## 🐛 Bug Report Template

If you find any issues during testing:

```
**Bug Title**: [Brief description]

**Steps to Reproduce**:
1. 
2. 
3. 

**Expected Behavior**: 

**Actual Behavior**: 

**Screenshots**: [If applicable]

**Environment**:
- Browser: 
- OS: 
- Python Version: 
```

---

## ✅ Testing Complete

Once all tests pass, the application is ready for:
- ✅ Demonstration
- ✅ Submission
- ✅ Deployment
- ✅ Production use

---

**Happy Testing! 🧪**
