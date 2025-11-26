import json
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, crud, schemas

def initialize_database():
    # Create tables in the database
    print("Creating database tables...")
    models.Base.metadata.create_all(bind=engine)
    print("Tables created.")

    db: Session = SessionLocal()

    # Check if the database is already populated
    if crud.get_templates(db):
        print("Database already contains data. Skipping initialization.")
        db.close()
        return

    # Load data from the JSON file
    try:
        with open("templates.json", "r") as f:
            templates_data = json.load(f)
    except FileNotFoundError:
        print("templates.json not found. No data to initialize.")
        db.close()
        return

    # Populate the database
    print(f"Initializing database with {len(templates_data)} templates from templates.json...")
    for tpl_data in templates_data:
        # 'last_modified' is in the JSON but not our DB model, so we remove it.
        tpl_data.pop('last_modified', None)
        template_schema = schemas.Template(**tpl_data)
        crud.create_template(db, template_schema)

    print("Database initialization complete.")
    db.close()

if __name__ == "__main__":
    initialize_database()

