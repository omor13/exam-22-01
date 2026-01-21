import mysql.connector
import os

def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("MYSQL_HOST", "localhost"),
            user=os.getenv("MYSQL_USER", "root"),
            password=os.getenv("MYSQL_PASSWORD", "password"),
            database=os.getenv("MYSQL_DATABASE", "weapons_db")
        )
        return connection
    except Exception as e:
        print(f"Database connection failed: {e}")
        raise

def create_table_if_not_exists():
    connection = get_db_connection()
    cursor = connection.cursor()
    
    sql = """
    CREATE TABLE IF NOT EXISTS weapons (
        id INT AUTO_INCREMENT PRIMARY KEY,
        weapon_id VARCHAR(255),
        weapon_name VARCHAR(255),
        weapon_type VARCHAR(255),
        range_km INT,
        weight_kg FLOAT,
        manufacturer VARCHAR(255),
        origin_country VARCHAR(255),
        storage_location VARCHAR(255),
        year_estimated INT,
        risk_level VARCHAR(50)
    )
    """
    
    cursor.execute(sql)
    connection.commit()
    cursor.close()
    connection.close()
