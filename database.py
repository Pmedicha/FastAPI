from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from urllib.parse import quote_plus

# URL encode the password to handle special characters like @
password = quote_plus("Prudhv@07")
db_url = f"postgresql://postgres:{password}@localhost:5433/postgres"
engine = create_engine(db_url)
Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)