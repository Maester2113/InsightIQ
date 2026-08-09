from app.database.connection import Base, engine
from app.models.dataset import Dataset

Base.metadata.create_all(bind=engine)
