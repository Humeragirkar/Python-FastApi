#SQLAlchemy is a Python ORM (Object Relational Mapper) used to connect Python applications with databases.

#ORM converts: Python objects  <--> Database tables

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://postgres:abc@localhost:5432/Inventory"
engine = create_engine(db_url) #create a connection between Python and the database.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind = engine) #This creates database sessions.

#flush -> Send pending(SQL) changes to DB temporarily.
#autocommit ->  Changes are NOT automatically saved. You must manually save using: session.commit()
