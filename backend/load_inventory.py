import sqlite3
import csv

DB_NAME = "inventory.db"

def load_inventory():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    # Clear existing data
    cur.execute("DELETE FROM inventory")

    with open("inventory.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cur.execute(
                "INSERT INTO inventory (name, stock) VALUES (?, ?)",
                (row["product_name"], int(row["current_stock"]))
            )

    conn.commit()
    conn.close()
    print("Inventory loaded successfully")

if __name__ == "__main__":
    load_inventory()
