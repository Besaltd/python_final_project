import pymysql
from pymysql.cursors import DictCursor
from dotenv import load_dotenv
import os

# ui_style
load_dotenv()

# Database connection configuration
config = {'host': os.getenv("MYSQL_READ_HOST"),
               'port': int(os.getenv("MYSQL_READ_PORT", 3306)),
               'user': os.getenv("MYSQL_READ_USER"),
               'password': os.getenv("MYSQL_READ_PASSWORD"),
               'database': os.getenv("MYSQL_READ_DB"),
               'cursorclass': DictCursor
}




