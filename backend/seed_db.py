from database import SessionLocal, engine
import models
from auth import get_password_hash

def seed_database():
    # Create tables if they don't exist
    models.Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # 1. Check if admin exists, if not create users
        admin = db.query(models.User).filter(models.User.email == "admin@cult.iitr.ac.in").first()
        if not admin:
            print("Creating default users...")
            admin_user = models.User(
                email="admin@cult.iitr.ac.in",
                hashed_password=get_password_hash("admin123"),
                role="admin"
            )
            regular_user = models.User(
                email="user@cult.iitr.ac.in",
                hashed_password=get_password_hash("user123"),
                role="user"
            )
            db.add(admin_user)
            db.add(regular_user)
            db.commit()
            print("Users created: admin@cult.iitr.ac.in (admin123), user@cult.iitr.ac.in (user123)")

        # 2. Check if assets exist, if not create sample assets
        asset_count = db.query(models.Asset).count()
        if asset_count == 0:
            print("Creating sample assets...")
            assets = [
                models.Asset(name="Nikon D850 DSLR", category="Photography", description="High resolution camera for cultural fests", quantity=3),
                models.Asset(name="Sony A7 III", category="Photography", description="Mirrorless camera for video recording", quantity=2),
                models.Asset(name="Yamaha Audio Mixer", category="Audio", description="16-channel audio mixer for live performances", quantity=1),
                models.Asset(name="Shure Wireless Mic", category="Audio", description="Professional vocal microphone", quantity=5),
                models.Asset(name="LED Par Cans (Set of 4)", category="Lighting", description="RGB Stage lighting", quantity=4),
                models.Asset(name="Traditional Folk Costume", category="Costumes", description="Assorted sizes", quantity=10),
                models.Asset(name="Projector Screen", category="Props", description="Large 120 inch portable screen", quantity=2)
            ]
            db.add_all(assets)
            db.commit()
            print(f"Created {len(assets)} sample assets.")
        else:
            print("Assets already exist in the database.")
            
        print("Database seeding completed successfully!")
            
    except Exception as e:
        print(f"An error occurred: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
