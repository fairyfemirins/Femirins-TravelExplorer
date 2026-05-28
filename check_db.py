from app import app, db

with app.app_context():
    print(db.engine.has_table('destination'))