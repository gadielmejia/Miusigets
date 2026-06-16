from app import create_app
from app.database.database import db

app = create_app()

with app.app_context():
    print(db.metadata.tables.keys())