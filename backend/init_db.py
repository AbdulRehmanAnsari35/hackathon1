"""Script to initialize the database tables."""
from sqlmodel import SQLModel
from app.core.database import engine
from app.models.todo import Todo
from app.models.user import User


def create_tables():
    """Create all database tables."""
    print("Creating database tables...")
    SQLModel.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    create_tables()