from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from datetime import datetime
import os

from models import db, User, Trek, Staff, Booking
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# Initialize database
db.init_app(app)

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Role-based access decorators
def admin_required(f):
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        if current_user.role != 'admin':
            flash('Access denied. Admin privileges required.', 'danger')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

def staff_required(f):
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        if current_user.role != 'staff':
            flash('Access denied. Staff privileges required.', 'danger')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

def user_required(f):
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        if current_user.role != 'user':
            flash('Access denied. User privileges required.', 'danger')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

# Routes
@app.route('/')
def index():
    if current_user.is_authenticated:
        if current_user.role == 'admin':
            return redirect(url_for('admin_dashboard'))
        elif current_user.role == 'staff':
            return redirect(url_for('staff_dashboard'))
        else:
            return redirect(url_for('user_dashboard'))
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = User.query.filter_by(email=email).first()
        
        if user and check_password_hash(user.password, password):
            if user.is_active:
                login_user(user)
                flash('Login successful!', 'success')
                return redirect(url_for('index'))
            else:
                flash('Your account has been deactivated. Please contact admin.', 'danger')
        else:
            flash('Invalid email or password.', 'danger')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        phone = request.form.get('phone')
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered.', 'danger')
            return redirect(url_for('register'))
        
        user = User(
            name=name,
            email=email,
            password=generate_password_hash(password),
            phone=phone,
            role='user'
        )
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logged out successfully.', 'success')
    return redirect(url_for('index'))

# Admin Routes
@app.route('/admin/dashboard')
@admin_required
def admin_dashboard():
    total_treks = Trek.query.count()
    total_users = User.query.filter_by(role='user').count()
    total_staff = User.query.filter_by(role='staff').count()
    total_bookings = Booking.query.count()
    
    recent_treks = Trek.query.order_by(Trek.created_at.desc()).limit(5).all()
    recent_bookings = Booking.query.order_by(Booking.booking_date.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html',
                         total_treks=total_treks,
                         total_users=total_users,
                         total_staff=total_staff,
                         total_bookings=total_bookings,
                         recent_treks=recent_treks,
                         recent_bookings=recent_bookings)

@app.route('/admin/treks')
@admin_required
def admin_treks():
    search = request.args.get('search', '')
    if search:
        treks = Trek.query.filter(
            (Trek.name.contains(search)) | (Trek.location.contains(search))
        ).all()
    else:
        treks = Trek.query.all()
    
    staff_list = User.query.filter_by(role='staff', is_active=True).all()
    return render_template('admin/treks.html', treks=treks, staff_list=staff_list)

@app.route('/admin/trek/add', methods=['POST'])
@admin_required
def admin_add_trek():
    name = request.form.get('name')
    location = request.form.get('location')
    difficulty = request.form.get('difficulty')
    duration = request.form.get('duration')
    available_slots = request.form.get('available_slots')
    start_date = request.form.get('start_date')
    end_date = request.form.get('end_date')
    description = request.form.get('description')
    price = request.form.get('price')
    
    trek = Trek(
        name=name,
        location=location,
        difficulty=difficulty,
        duration=int(duration),
        available_slots=int(available_slots),
        total_slots=int(available_slots),
        start_date=datetime.strptime(start_date, '%Y-%m-%d').date(),
        end_date=datetime.strptime(end_date, '%Y-%m-%d').date(),
        description=description,
        price=float(price),
        status='Pending'
    )
    
    db.session.add(trek)
    db.session.commit()
    
    flash('Trek added successfully!', 'success')
    return redirect(url_for('admin_treks'))

@app.route('/admin/trek/edit/<int:trek_id>', methods=['POST'])
@admin_required
def admin_edit_trek(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    
    trek.name = request.form.get('name')
    trek.location = request.form.get('location')
    trek.difficulty = request.form.get('difficulty')
    trek.duration = int(request.form.get('duration'))
    trek.available_slots = int(request.form.get('available_slots'))
    trek.start_date = datetime.strptime(request.form.get('start_date'), '%Y-%m-%d').date()
    trek.end_date = datetime.strptime(request.form.get('end_date'), '%Y-%m-%d').date()
    trek.description = request.form.get('description')
    trek.price = float(request.form.get('price'))
    trek.status = request.form.get('status')
    
    db.session.commit()
    
    flash('Trek updated successfully!', 'success')
    return redirect(url_for('admin_treks'))

@app.route('/admin/trek/delete/<int:trek_id>')
@admin_required
def admin_delete_trek(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    
    # Check if there are bookings
    if trek.bookings:
        flash('Cannot delete trek with existing bookings.', 'danger')
        return redirect(url_for('admin_treks'))
    
    db.session.delete(trek)
    db.session.commit()
    
    flash('Trek deleted successfully!', 'success')
    return redirect(url_for('admin_treks'))

@app.route('/admin/trek/assign/<int:trek_id>', methods=['POST'])
@admin_required
def admin_assign_staff(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    staff_id = request.form.get('staff_id')
    
    if staff_id:
        staff = User.query.get(int(staff_id))
        if staff and staff.role == 'staff':
            trek.assigned_staff_id = staff.id
            db.session.commit()
            flash('Staff assigned successfully!', 'success')
        else:
            flash('Invalid staff member.', 'danger')
    else:
        trek.assigned_staff_id = None
        db.session.commit()
        flash('Staff unassigned successfully!', 'success')
    
    return redirect(url_for('admin_treks'))

@app.route('/admin/staff')
@admin_required
def admin_staff():
    search = request.args.get('search', '')
    if search:
        staff_list = User.query.filter(
            User.role == 'staff',
            (User.name.contains(search)) | (User.email.contains(search))
        ).all()
    else:
        staff_list = User.query.filter_by(role='staff').all()
    
    return render_template('admin/staff.html', staff_list=staff_list)

@app.route('/admin/staff/add', methods=['POST'])
@admin_required
def admin_add_staff():
    name = request.form.get('name')
    email = request.form.get('email')
    password = request.form.get('password')
    phone = request.form.get('phone')
    
    if User.query.filter_by(email=email).first():
        flash('Email already registered.', 'danger')
        return redirect(url_for('admin_staff'))
    
    staff = User(
        name=name,
        email=email,
        password=generate_password_hash(password),
        phone=phone,
        role='staff'
    )
    
    db.session.add(staff)
    db.session.commit()
    
    flash('Staff added successfully!', 'success')
    return redirect(url_for('admin_staff'))

@app.route('/admin/staff/toggle/<int:staff_id>')
@admin_required
def admin_toggle_staff(staff_id):
    staff = User.query.get_or_404(staff_id)
    
    if staff.role != 'staff':
        flash('Invalid staff member.', 'danger')
        return redirect(url_for('admin_staff'))
    
    staff.is_active = not staff.is_active
    db.session.commit()
    
    status = 'activated' if staff.is_active else 'deactivated'
    flash(f'Staff {status} successfully!', 'success')
    return redirect(url_for('admin_staff'))

@app.route('/admin/users')
@admin_required
def admin_users():
    search = request.args.get('search', '')
    if search:
        users = User.query.filter(
            User.role == 'user',
            (User.name.contains(search)) | (User.email.contains(search))
        ).all()
    else:
        users = User.query.filter_by(role='user').all()
    
    return render_template('admin/users.html', users=users)

@app.route('/admin/user/toggle/<int:user_id>')
@admin_required
def admin_toggle_user(user_id):
    user = User.query.get_or_404(user_id)
    
    if user.role != 'user':
        flash('Invalid user.', 'danger')
        return redirect(url_for('admin_users'))
    
    user.is_active = not user.is_active
    db.session.commit()
    
    status = 'activated' if user.is_active else 'blacklisted'
    flash(f'User {status} successfully!', 'success')
    return redirect(url_for('admin_users'))

@app.route('/admin/bookings')
@admin_required
def admin_bookings():
    bookings = Booking.query.order_by(Booking.booking_date.desc()).all()
    return render_template('admin/bookings.html', bookings=bookings)

# Staff Routes
@app.route('/staff/dashboard')
@staff_required
def staff_dashboard():
    assigned_treks = Trek.query.filter_by(assigned_staff_id=current_user.id).all()
    total_participants = sum([trek.total_slots - trek.available_slots for trek in assigned_treks])
    
    return render_template('staff/dashboard.html',
                         assigned_treks=assigned_treks,
                         total_participants=total_participants)

@app.route('/staff/trek/<int:trek_id>')
@staff_required
def staff_trek_detail(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    
    if trek.assigned_staff_id != current_user.id:
        flash('Access denied. You are not assigned to this trek.', 'danger')
        return redirect(url_for('staff_dashboard'))
    
    bookings = Booking.query.filter_by(trek_id=trek_id).all()
    return render_template('staff/trek_detail.html', trek=trek, bookings=bookings)

@app.route('/staff/trek/update/<int:trek_id>', methods=['POST'])
@staff_required
def staff_update_trek(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    
    if trek.assigned_staff_id != current_user.id:
        flash('Access denied. You are not assigned to this trek.', 'danger')
        return redirect(url_for('staff_dashboard'))
    
    available_slots = request.form.get('available_slots')
    status = request.form.get('status')
    
    if available_slots:
        trek.available_slots = int(available_slots)
    
    if status:
        trek.status = status
    
    db.session.commit()
    
    flash('Trek updated successfully!', 'success')
    return redirect(url_for('staff_trek_detail', trek_id=trek_id))

# User Routes
@app.route('/user/dashboard')
@user_required
def user_dashboard():
    bookings = Booking.query.filter_by(user_id=current_user.id).order_by(Booking.booking_date.desc()).all()
    available_treks = Trek.query.filter_by(status='Open').filter(Trek.available_slots > 0).all()
    
    return render_template('user/dashboard.html',
                         bookings=bookings,
                         available_treks=available_treks)

@app.route('/user/treks')
@user_required
def user_treks():
    search = request.args.get('search', '')
    difficulty = request.args.get('difficulty', '')
    location = request.args.get('location', '')
    
    query = Trek.query.filter_by(status='Open').filter(Trek.available_slots > 0)
    
    if search:
        query = query.filter(Trek.name.contains(search))
    
    if difficulty:
        query = query.filter_by(difficulty=difficulty)
    
    if location:
        query = query.filter(Trek.location.contains(location))
    
    treks = query.all()
    
    return render_template('user/treks.html', treks=treks)

@app.route('/user/trek/<int:trek_id>')
@user_required
def user_trek_detail(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    
    # Check if user already booked this trek
    existing_booking = Booking.query.filter_by(
        user_id=current_user.id,
        trek_id=trek_id,
        status='Booked'
    ).first()
    
    return render_template('user/trek_detail.html', trek=trek, existing_booking=existing_booking)

@app.route('/user/trek/book/<int:trek_id>', methods=['POST'])
@user_required
def user_book_trek(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    
    # Validation
    if trek.status != 'Open':
        flash('This trek is not open for booking.', 'danger')
        return redirect(url_for('user_trek_detail', trek_id=trek_id))
    
    if trek.available_slots <= 0:
        flash('No slots available for this trek.', 'danger')
        return redirect(url_for('user_trek_detail', trek_id=trek_id))
    
    # Check if already booked
    existing_booking = Booking.query.filter_by(
        user_id=current_user.id,
        trek_id=trek_id,
        status='Booked'
    ).first()
    
    if existing_booking:
        flash('You have already booked this trek.', 'danger')
        return redirect(url_for('user_trek_detail', trek_id=trek_id))
    
    # Create booking
    booking = Booking(
        user_id=current_user.id,
        trek_id=trek_id,
        status='Booked'
    )
    
    trek.available_slots -= 1
    
    db.session.add(booking)
    db.session.commit()
    
    flash('Trek booked successfully!', 'success')
    return redirect(url_for('user_dashboard'))

@app.route('/user/booking/cancel/<int:booking_id>')
@user_required
def user_cancel_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    
    if booking.user_id != current_user.id:
        flash('Access denied.', 'danger')
        return redirect(url_for('user_dashboard'))
    
    if booking.status != 'Booked':
        flash('Cannot cancel this booking.', 'danger')
        return redirect(url_for('user_dashboard'))
    
    booking.status = 'Cancelled'
    booking.trek.available_slots += 1
    
    db.session.commit()
    
    flash('Booking cancelled successfully!', 'success')
    return redirect(url_for('user_dashboard'))

@app.route('/user/profile', methods=['GET', 'POST'])
@user_required
def user_profile():
    if request.method == 'POST':
        current_user.name = request.form.get('name')
        current_user.phone = request.form.get('phone')
        
        new_password = request.form.get('new_password')
        if new_password:
            current_user.password = generate_password_hash(new_password)
        
        db.session.commit()
        
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('user_profile'))
    
    return render_template('user/profile.html')

# Initialize database and create admin
def init_db():
    with app.app_context():
        # Drop all tables and recreate (for fresh deployment)
        db.create_all()
        
        # Create admin if not exists
        try:
            admin = User.query.filter_by(email='admin@trek.com').first()
            if not admin:
                admin = User(
                    name='Admin',
                    email='admin@trek.com',
                    password=generate_password_hash('admin123'),
                    phone='1234567890',
                    role='admin'
                )
                db.session.add(admin)
                db.session.commit()
                print('Admin created: admin@trek.com / admin123')
        except Exception as e:
            print(f'Error creating admin: {e}')
            db.session.rollback()

# Create tables before first request
@app.before_request
def create_tables():
    try:
        db.create_all()
    except Exception as e:
        print(f"Error creating tables: {e}")

# Initialize database on startup
try:
    with app.app_context():
        db.create_all()
        # Create admin if not exists
        admin = User.query.filter_by(email='admin@trek.com').first()
        if not admin:
            admin = User(
                name='Admin',
                email='admin@trek.com',
                password=generate_password_hash('admin123'),
                phone='1234567890',
                role='admin'
            )
            db.session.add(admin)
            db.session.commit()
except Exception as e:
    print(f"Startup initialization error: {e}")

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5001)
