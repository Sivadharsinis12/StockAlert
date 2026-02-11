import pandas as pd
from database import SessionLocal, engine
from models import Product, Base

# ✅ CREATE TABLES FIRST
Base.metadata.create_all(bind=engine)

db = SessionLocal()

df = pd.read_csv("inventory.csv")
print(df)
print("Rows:", len(df))


for _, row in df.iterrows():
    product = Product(
        product_name=row["product_name"],
        category=row["category"],
        current_stock=int(row["current_stock"]),
        min_limit=int(row["min_limit"])
    )
    db.add(product)

db.commit()
db.close()

print("✅ inventory loaded successfully")
