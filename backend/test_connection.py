from app.db.connection import db


try:
    db.driver.verify_connectivity()
    print("✅ Connected to CognoDB successfully.")
except Exception as error:
    print("❌ Connection failed.")
    print(f"Error type: {type(error).__name__}")
    print(f"Error: {error}")
finally:
    db.close()