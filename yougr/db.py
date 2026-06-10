import mysql.connector
from datetime import datetime, timezone
import json

def create_database():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz"
    )
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS yougr")
    cursor.close()
    conn.close()

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="yougr"
    )

def create_category_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS product_url (
            id INT AUTO_INCREMENT PRIMARY KEY,
            category_url TEXT,
            product_url TEXT,
            status VARCHAR(25) DEFAULT 'pending'
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

def insert_product_url(data):
    conn = get_connection()
    cursor = conn.cursor()
    query = """
        INSERT INTO product_url (category_url, product_url, status)
        VALUES (%s, %s, %s)
    """
    cursor.execute(query, (data['category_url'], data['product_url'], 'pending'))
    conn.commit()
    cursor.close()
    conn.close()

def fetch_product_url():
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT DISTINCT product_url FROM product_url WHERE status = 'pending'"
    cursor.execute(query)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def create_product_details_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INT AUTO_INCREMENT PRIMARY KEY,
            product_url TEXT,
            product_name TEXT,
            sku VARCHAR(50),
            price VARCHAR(20),
            currency VARCHAR(10),
            images JSON,
            color_variants JSON,
            sizes JSON,
            details JSON,
            description JSON,
            features JSON,
            TimeStamp TEXT
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

def insert_product_details(data):
    conn = get_connection()
    cursor = conn.cursor()

    ts = datetime.now(timezone.utc).strftime("%d-%m-%Y T%H:%M:%SZ")

    cursor.execute("""
        INSERT INTO products 
            (product_url, product_name, sku, price, currency, images, color_variants, sizes, details, description, features, TimeStamp)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        data["product_url"],
        data["product_name"],
        data["sku"],
        data["price"],
        data["currency"],
        json.dumps(data.get("images", [])),
        json.dumps(data.get("color_variants", [])),
        json.dumps(data.get("sizes", {})),
        json.dumps(data.get("details", [])),
        json.dumps(data.get("description", [])),
        json.dumps(data.get("features", [])),
        ts
    ))

    product_id = cursor.lastrowid
    conn.commit()
    cursor.close()
    conn.close()
    print(f"Product '{data['product_name']}' inserted with ID {product_id}")
    return product_id

def update_status(url):
    conn = get_connection()
    cursor = conn.cursor()
    query = "UPDATE product_url SET status = 'success' WHERE product_url = %s"
    cursor.execute(query, (url,))
    conn.commit()
    cursor.close()
    conn.close()