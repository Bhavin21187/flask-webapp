import os

MYSQL_USER = os.getenv("MYSQL_USER", "bhavin")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "Writer@123")
MYSQL_HOST = os.getenv("MYSQL_HOST", "mysql")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "mydb")  # ✅ Use MYSQL_DATABASE instead of MYSQL_DB
