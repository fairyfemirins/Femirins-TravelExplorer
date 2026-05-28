from app import db

class Destination(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    continent = db.Column(db.String(50), nullable=False)
    region = db.Column(db.String(50), nullable=False)
    country = db.Column(db.String(50), nullable=False)
    climate = db.Column(db.String(50), nullable=False)
    min_price = db.Column(db.Float, nullable=False)
    image_url = db.Column(db.String(200), nullable=True)

def init_db():
    db.create_all()
    if not Destination.query.first():
        destinations = [
            Destination(name="Paris", continent="Europe", region="Western Europe", country="France", climate="Temperate", min_price=350.0, image_url="https://images.unsplash.com/photo-1502602898536-47ad22581b52"),
            Destination(name="Tokyo", continent="Asia", region="East Asia", country="Japan", climate="Temperate", min_price=800.0, image_url="https://images.unsplash.com/photo-1540959733332-eab4deabeeaf"),
            Destination(name="Cairo", continent="Africa", region="North Africa", country="Egypt", climate="Desert", min_price=450.0, image_url="https://images.unsplash.com/photo-1572252009286-16404a265f49"),
            Destination(name="Rio de Janeiro", continent="South America", region="Brazil", country="Brazil", climate="Tropical", min_price=550.0, image_url="https://images.unsplash.com/photo-1516306580123-e6e52b1b7b5f"),
            Destination(name="Sydney", continent="Oceania", region="Australia", country="Australia", climate="Temperate", min_price=950.0, image_url="https://images.unsplash.com/photo-1506973035872-a4ec16b8e8d9"),
            Destination(name="New York", continent="North America", region="Northeast", country="USA", climate="Temperate", min_price=200.0, image_url="https://images.unsplash.com/photo-1496442226666-8d4d0e62e6e9"),
            Destination(name="Cape Town", continent="Africa", region="Southern Africa", country="South Africa", climate="Mediterranean", min_price=600.0, image_url="https://images.unsplash.com/photo-1524492412937-b28074a5d7da"),
            Destination(name="Bangkok", continent="Asia", region="Southeast Asia", country="Thailand", climate="Tropical", min_price=500.0, image_url="https://images.unsplash.com/photo-1563492065599-3520f775eeed"),
        ]
        db.session.bulk_save_objects(destinations)
        db.session.commit()