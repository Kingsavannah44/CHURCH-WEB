from database import events_collection, projects_collection, ministries_collection, leadership_collection
from datetime import datetime

# Sample events data
events_data = [
    {
        "title": "Sunday Worship Service",
        "date": "Every Sunday",
        "time": "9:00 AM - 1:00 PM",
        "location": "Main Sanctuary",
        "description": "Join us for worship, prayer, and powerful teaching from God's Word.",
        "image": "https://images.unsplash.com/photo-1507692049790-de58290a4334?w=400",
        "category": "Weekly",
        "featured": True
    },
    {
        "title": "Youth Conference 2024",
        "date": "March 15-17, 2024",
        "time": "6:00 PM - 9:00 PM",
        "location": "Youth Hall",
        "description": "Three days of worship, teaching, and fellowship for our young people.",
        "image": "https://images.unsplash.com/photo-1511632765486-a01980e01a18?w=400",
        "category": "Special",
        "featured": True
    },
    {
        "title": "Prayer & Fasting",
        "date": "Every Thursday",
        "time": "6:00 AM - 6:00 PM",
        "location": "Prayer Room",
        "description": "Join us for a day of seeking God's face through prayer and fasting.",
        "image": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400",
        "category": "Weekly",
        "featured": False
    }
]

# Sample projects data
projects_data = [
    {
        "title": "New Church Building",
        "description": "Construction of a new 500-seat sanctuary",
        "status": "ongoing",
        "start_date": "2024-01-01",
        "budget": 500000.0,
        "image": "https://images.unsplash.com/photo-1507692049790-de58290a4334?w=400"
    },
    {
        "title": "Community Water Well",
        "description": "Providing clean water access to the local community",
        "status": "completed",
        "start_date": "2023-06-01",
        "end_date": "2023-12-01",
        "budget": 25000.0,
        "image": "https://images.unsplash.com/photo-1469571486292-0ba58a3f068b?w=400"
    }
]

# Sample ministries data
ministries_data = [
    {
        "name": "Youth Ministry",
        "description": "Empowering young people to live for Christ",
        "leader": "Pastor John Doe",
        "meeting_time": "Saturdays 4:00 PM",
        "location": "Youth Hall",
        "image": "https://images.unsplash.com/photo-1511632765486-a01980e01a18?w=400",
        "category": "youth"
    },
    {
        "name": "Women's Ministry",
        "description": "Building strong women of faith",
        "leader": "Pastor Jane Smith",
        "meeting_time": "Wednesdays 6:00 PM",
        "location": "Fellowship Hall",
        "image": "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=400",
        "category": "women"
    }
]

# Sample leadership data
leadership_data = [
    {
        "name": "Pastor David Kimani",
        "position": "Senior Pastor",
        "bio": "Leading Ahava Church with passion for God's word and community service.",
        "image": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400",
        "email": "pastor@ahavachurch.org"
    },
    {
        "name": "Pastor Grace Wanjiku",
        "position": "Associate Pastor",
        "bio": "Dedicated to women's ministry and community outreach programs.",
        "image": "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=400",
        "email": "grace@ahavachurch.org"
    }
]

def seed_database():
    # Clear existing data
    events_collection.delete_many({})
    projects_collection.delete_many({})
    ministries_collection.delete_many({})
    leadership_collection.delete_many({})
    
    # Insert sample data
    events_collection.insert_many(events_data)
    projects_collection.insert_many(projects_data)
    ministries_collection.insert_many(ministries_data)
    leadership_collection.insert_many(leadership_data)
    
    print("Database seeded successfully!")

if __name__ == "__main__":
    seed_database()