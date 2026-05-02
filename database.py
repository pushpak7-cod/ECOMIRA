import sqlite3
import os
from flask_bcrypt import Bcrypt
from config import DATABASE

bcrypt = Bcrypt()


def get_db():
    """Get a database connection with row factory."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """Initialize database with schema and seed data."""
    db = get_db()
    schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
    with open(schema_path, 'r') as f:
        db.executescript(f.read())

    # Seed government officials if not exists
    officials = [
        ('GOV-MBMC-001', 'Dr. Sanjay Katkar', 'All Wards'),
        ('GOV-MBMC-002', 'Mrs. Priya Sharma', 'Ward 1-20'),
        ('GOV-MBMC-003', 'Mr. Rajesh Patil', 'Ward 21-40'),
        ('GOV-MBMC-004', 'Mrs. Anjali Deshmukh', 'Ward 41-60'),
        ('GOV-MBMC-005', 'Mr. Vikram Joshi', 'Ward 61-76'),
    ]
    for oid, name, ward in officials:
        existing = db.execute('SELECT id FROM officials WHERE official_id = ?', (oid,)).fetchone()
        if not existing:
            pw_hash = bcrypt.generate_password_hash('EcoMira@2024').decode('utf-8')
            db.execute(
                'INSERT INTO officials (official_id, full_name, ward_jurisdiction, password_hash) VALUES (?, ?, ?, ?)',
                (oid, name, ward, pw_hash)
            )

    # Seed sample initiatives if none exist
    count = db.execute('SELECT COUNT(*) FROM initiatives').fetchone()[0]
    if count == 0:
        initiatives = [
            ('Mira Road Beach Cleanup Drive', 'Cleanup', 'Join us for a massive beach cleanup along the Mira Road coastline. Help remove plastic waste and debris from our beautiful shoreline.', 'Remove 500 kg of waste from the beach', '2026-04-15', '07:00 AM', 'Mira Road Beach, near Sheetal Nagar', 'Ward 5 - Mira Road West', 'MBMC Environment Dept.', 200, 'waste_collected', 'upcoming'),
            ('Ward 12 Tree Plantation Campaign', 'Tree Plantation', 'A massive tree plantation drive to increase green cover in Ward 12. Saplings of Neem, Peepal, and Banyan will be planted along roadside and parks.', 'Plant 500 trees across Ward 12 parks and roadsides', '2026-04-20', '08:00 AM', 'Shivaji Park, Bhayandar East', 'Ward 12 - Bhayandar East', 'MBMC + Green Mira NGO', 150, 'tree_planted', 'upcoming'),
            ('Kashimira Recycling Collection Drive', 'Recycling', 'Bring your recyclable waste — paper, plastic, glass, e-waste — to designated collection points across Kashimira.', 'Collect 1000 kg of recyclable materials', '2026-04-10', '09:00 AM', 'Kashimira Junction Community Hall', 'Ward 30 - Kashimira', 'MBMC Solid Waste Dept.', 100, 'recycling_dropoff', 'upcoming'),
            ('Navghar Lake Water Conservation Workshop', 'Water Conservation', 'Learn about rainwater harvesting, water recycling, and conservation techniques. Hands-on workshop with practical demonstrations.', 'Train 100 citizens in water conservation techniques', '2026-05-01', '10:00 AM', 'Navghar Community Center', 'Ward 45 - Navghar', 'MBMC Water Dept. + Jal Seva Foundation', 100, 'water_activity', 'upcoming'),
            ('Bhayandar West Energy Audit Campaign', 'Energy', 'Free energy audit sessions for residential buildings in Bhayandar West. Learn to reduce your electricity consumption by up to 30%.', 'Audit 50 residential buildings', '2026-05-10', '09:00 AM', 'Bhayandar West Community Hall', 'Ward 55 - Bhayandar West', 'MBMC + Bureau of Energy Efficiency', 80, 'energy_audit', 'upcoming'),
            ('Uttan Mangrove Conservation Drive', 'Cleanup', 'Protect the vital mangrove ecosystem at Uttan. Join us to clean up debris, plant mangrove saplings, and learn about coastal ecology.', 'Clean 2 km of mangrove coastline and plant 200 mangrove saplings', '2026-03-25', '06:30 AM', 'Uttan Village Beach', 'Ward 70 - Uttan', 'MBMC + Coastal Conservation Society', 120, 'tree_planted', 'ongoing'),
            ('Mira-Bhayandar Eco Awareness Rally', 'Awareness', 'A city-wide awareness campaign covering all major wards. Educate citizens about waste segregation, water conservation, and green living.', 'Reach 5000 citizens across 10 wards', '2026-03-05', '08:00 AM', 'MBMC headquarters to Mira Road Station', 'All Wards', 'MBMC', 300, 'awareness_event', 'completed'),
            ('Ward 18 Nullah Cleaning Drive', 'Cleanup', 'Clean the open nullah (drain) passing through Ward 18. Remove solid waste and improve water flow before monsoon season.', 'Clean 3 km stretch of nullah', '2026-03-10', '07:00 AM', 'Sector 7, Mira Road East', 'Ward 18 - Mira Road East', 'MBMC Drainage Dept.', 100, 'waste_collected', 'completed'),
        ]
        for init in initiatives:
            db.execute(
                '''INSERT INTO initiatives (title, type, description, goals, date, time, location, ward, organizer, max_volunteers, token_reward_type, status, created_by)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)''',
                init
            )

    db.commit()
    db.close()
