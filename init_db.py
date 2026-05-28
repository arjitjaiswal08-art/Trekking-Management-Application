"""
Database initialization script for production deployment
"""
from app import app, db
from models import User
from werkzeug.security import generate_password_hash

def init_database():
    with app.app_context():
        print("Creating database tables...")
        db.create_all()
        print("Database tables created successfully!")
        
        # Create admin user if not exists
        try:
            admin = User.query.filter_by(email='admin@trek.com').first()
            if not admin:
                admin = User(
                    name='Admin',
                    email='admin@trek.com',
                    password=generate_password_hash('admin123'),
                    phone='1234567890',
                    role='admin',
                    is_active=True
                )
                db.session.add(admin)
                db.session.commit()
                print("✅ Admin user created successfully!")
                print("   Email: admin@trek.com")
                print("   Password: admin123")
                print("   ⚠️  IMPORTANT: Change the admin password after first login!")
            else:
                print("✅ Admin user already exists")
        except Exception as e:
            print(f"❌ Error creating admin user: {e}")
            db.session.rollback()

if __name__ == '__main__':
    init_database()
