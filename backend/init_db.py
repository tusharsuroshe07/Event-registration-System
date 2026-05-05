import pymysql

# Connect to MySQL server to create the database if it doesn't exist
connection = pymysql.connect(
    host='localhost',
    user='root',
    password='i3f7ceze'
)

try:
    with connection.cursor() as cursor:
        cursor.execute("CREATE DATABASE IF NOT EXISTS event_registration")
        print("Database 'event_registration' checked/created successfully.")
    connection.commit()
finally:
    connection.close()

# Now trigger SQLAlchemy to create tables
from database import engine
from models import Base

Base.metadata.create_all(bind=engine)
print("Tables created successfully.")
