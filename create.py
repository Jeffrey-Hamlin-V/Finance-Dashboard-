from backend.database import engine, Base
from backend.models import User, Statement  # 👈 THIS IS REQUIRED

Base.metadata.create_all(bind=engine)
print("✅ Tables created: users, statements")
