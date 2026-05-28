"""
Seed script to populate the database with sample data for testing
"""

from app import app, db
from models import User, Trek, Booking
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta

def seed_database():
    with app.app_context():
        print("Seeding database with sample data...")
        print("=" * 50)
        
        # Check if data already exists
        if Trek.query.count() > 0:
            print("Database already contains data. Skipping seed.")
            return
        
        # Create sample staff members
        staff1 = User(
            name="Rajesh Kumar",
            email="rajesh@trek.com",
            password=generate_password_hash("staff123"),
            phone="9876543210",
            role="staff",
            is_active=True
        )
        
        staff2 = User(
            name="Priya Sharma",
            email="priya@trek.com",
            password=generate_password_hash("staff123"),
            phone="9876543211",
            role="staff",
            is_active=True
        )
        
        staff3 = User(
            name="Amit Patel",
            email="amit@trek.com",
            password=generate_password_hash("staff123"),
            phone="9876543212",
            role="staff",
            is_active=True
        )
        
        db.session.add_all([staff1, staff2, staff3])
        db.session.commit()
        print(f"✓ Created {3} staff members")
        
        # Create sample users
        user1 = User(
            name="Arjun Singh",
            email="arjun@example.com",
            password=generate_password_hash("user123"),
            phone="9123456780",
            role="user",
            is_active=True
        )
        
        user2 = User(
            name="Sneha Reddy",
            email="sneha@example.com",
            password=generate_password_hash("user123"),
            phone="9123456781",
            role="user",
            is_active=True
        )
        
        user3 = User(
            name="Vikram Mehta",
            email="vikram@example.com",
            password=generate_password_hash("user123"),
            phone="9123456782",
            role="user",
            is_active=True
        )
        
        db.session.add_all([user1, user2, user3])
        db.session.commit()
        print(f"✓ Created {3} sample users")
        
        # Create sample treks
        today = datetime.now().date()
        
        trek1 = Trek(
            name="Himalayan Valley Trek",
            location="Manali, Himachal Pradesh",
            difficulty="Easy",
            duration=3,
            available_slots=15,
            total_slots=20,
            start_date=today + timedelta(days=15),
            end_date=today + timedelta(days=18),
            description="A beautiful trek through the scenic valleys of Himachal Pradesh. Perfect for beginners with stunning mountain views.",
            price=3500.00,
            status="Open",
            assigned_staff_id=staff1.id
        )
        
        trek2 = Trek(
            name="Roopkund Mystery Lake",
            location="Uttarakhand",
            difficulty="Moderate",
            duration=7,
            available_slots=10,
            total_slots=15,
            start_date=today + timedelta(days=20),
            end_date=today + timedelta(days=27),
            description="Trek to the mysterious Roopkund Lake, known for ancient skeletal remains. A moderate difficulty trek with breathtaking views.",
            price=8500.00,
            status="Open",
            assigned_staff_id=staff2.id
        )
        
        trek3 = Trek(
            name="Everest Base Camp",
            location="Nepal",
            difficulty="Hard",
            duration=14,
            available_slots=8,
            total_slots=10,
            start_date=today + timedelta(days=30),
            end_date=today + timedelta(days=44),
            description="The ultimate trekking experience to Everest Base Camp. Challenging terrain, high altitude, and spectacular views of the world's highest peak.",
            price=45000.00,
            status="Open",
            assigned_staff_id=staff3.id
        )
        
        trek4 = Trek(
            name="Valley of Flowers",
            location="Uttarakhand",
            difficulty="Easy",
            duration=5,
            available_slots=18,
            total_slots=25,
            start_date=today + timedelta(days=10),
            end_date=today + timedelta(days=15),
            description="Experience the UNESCO World Heritage Site with diverse alpine flowers and stunning meadows. Best visited during monsoon season.",
            price=5500.00,
            status="Open",
            assigned_staff_id=staff1.id
        )
        
        trek5 = Trek(
            name="Chadar Trek",
            location="Ladakh",
            difficulty="Hard",
            duration=9,
            available_slots=6,
            total_slots=12,
            start_date=today + timedelta(days=45),
            end_date=today + timedelta(days=54),
            description="Walk on the frozen Zanskar River in the heart of winter. One of the most unique and challenging treks in India.",
            price=25000.00,
            status="Approved",
            assigned_staff_id=staff3.id
        )
        
        trek6 = Trek(
            name="Kedarkantha Summit",
            location="Uttarakhand",
            difficulty="Moderate",
            duration=6,
            available_slots=12,
            total_slots=20,
            start_date=today + timedelta(days=25),
            end_date=today + timedelta(days=31),
            description="A perfect winter trek with snow-covered trails and panoramic views of Himalayan peaks. Ideal for first-time winter trekkers.",
            price=7500.00,
            status="Open",
            assigned_staff_id=staff2.id
        )
        
        trek7 = Trek(
            name="Sandakphu Trek",
            location="West Bengal",
            difficulty="Moderate",
            duration=6,
            available_slots=14,
            total_slots=18,
            start_date=today + timedelta(days=35),
            end_date=today + timedelta(days=41),
            description="Trek to the highest peak in West Bengal with views of four of the world's five highest peaks including Everest and Kanchenjunga.",
            price=9500.00,
            status="Pending",
            assigned_staff_id=staff1.id
        )
        
        trek8 = Trek(
            name="Hampta Pass Circuit",
            location="Himachal Pradesh",
            difficulty="Moderate",
            duration=5,
            available_slots=16,
            total_slots=20,
            start_date=today + timedelta(days=18),
            end_date=today + timedelta(days=23),
            description="Cross from the lush Kullu Valley to the barren Lahaul Valley. Experience dramatic landscape changes in a single trek.",
            price=6500.00,
            status="Open",
            assigned_staff_id=staff2.id
        )
        
        db.session.add_all([trek1, trek2, trek3, trek4, trek5, trek6, trek7, trek8])
        db.session.commit()
        print(f"✓ Created {8} sample treks")
        
        # Create sample bookings
        booking1 = Booking(
            user_id=user1.id,
            trek_id=trek1.id,
            status="Booked"
        )
        
        booking2 = Booking(
            user_id=user2.id,
            trek_id=trek1.id,
            status="Booked"
        )
        
        booking3 = Booking(
            user_id=user1.id,
            trek_id=trek2.id,
            status="Booked"
        )
        
        booking4 = Booking(
            user_id=user3.id,
            trek_id=trek4.id,
            status="Booked"
        )
        
        db.session.add_all([booking1, booking2, booking3, booking4])
        
        # Update available slots
        trek1.available_slots -= 2
        trek2.available_slots -= 1
        trek4.available_slots -= 1
        
        db.session.commit()
        print(f"✓ Created {4} sample bookings")
        
        print("=" * 50)
        print("Database seeded successfully!")
        print()
        print("Sample Credentials:")
        print("-" * 50)
        print("Admin:")
        print("  Email: admin@trek.com")
        print("  Password: admin123")
        print()
        print("Staff:")
        print("  Email: rajesh@trek.com / priya@trek.com / amit@trek.com")
        print("  Password: staff123")
        print()
        print("Users:")
        print("  Email: arjun@example.com / sneha@example.com / vikram@example.com")
        print("  Password: user123")
        print("=" * 50)

if __name__ == "__main__":
    seed_database()
