import os
from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from datetime import datetime
import csv

app = FastAPI()

# -------------------- CORS --------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------- STATIC FILES --------------------
app.mount("/static", StaticFiles(directory=os.path.join(os.path.dirname(__file__), "static")), name="static")
templates = Jinja2Templates(directory=os.path.join(os.path.dirname(__file__), "templates"))

# -------------------- HTML PAGES --------------------
@app.get("/")
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/dashboard")
@app.get("/dashboard.html")
def dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})

@app.get("/history")
@app.get("/history.html")
def history(request: Request):
    return templates.TemplateResponse("history.html", {"request": request})

@app.get("/update")
@app.get("/update.html")
def update(request: Request):
    return templates.TemplateResponse("update.html", {"request": request})

@app.get("/reorder")
@app.get("/reorder.html")
def reorder(request: Request):
    return templates.TemplateResponse("reorder.html", {"request": request})

# -------------------- FILES --------------------
INVENTORY_FILE = os.path.join(os.path.dirname(__file__), "inventory.csv")
HISTORY_FILE = os.path.join(os.path.dirname(__file__), "history.csv")

# -------------------- MODELS --------------------
class StockUpdate(BaseModel):
    product_id: int
    type: str           # "add" or "reduce"
    quantity: int
    reason: str = ""
    remarks: str = ""

# -------------------- HELPERS --------------------
def read_inventory():
    with open(INVENTORY_FILE, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def write_inventory(rows):
    with open(INVENTORY_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["product_name", "category", "min_limit", "current_stock"]
        )
        writer.writeheader()
        writer.writerows(rows)

def append_history(row):
    file_exists = os.path.exists(HISTORY_FILE)
    with open(HISTORY_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["product_name", "change", "type", "reason", "remarks", "time"]
        )
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)

# -------------------- API: UPDATE STOCK --------------------
@app.post("/api/update-stock")
def update_stock(data: StockUpdate):
    inventory = read_inventory()
    if data.product_id < 0 or data.product_id >= len(inventory):
        raise HTTPException(status_code=404, detail="Product not found")

    item = inventory[data.product_id]
    product_name = item["product_name"]
    current = int(item["current_stock"])

    if data.type == "reduce" and current < data.quantity:
        raise HTTPException(status_code=400, detail="Not enough stock")

    new_stock = current + data.quantity if data.type == "add" else current - data.quantity
    item["current_stock"] = str(new_stock)

    append_history({
        "product_name": product_name,
        "change": data.quantity if data.type == "add" else -data.quantity,
        "type": data.type,
        "reason": data.reason,
        "remarks": data.remarks,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    write_inventory(inventory)

    return {
        "message": "Stock updated successfully",
        "new_stock": new_stock
    }

# -------------------- API: HISTORY --------------------
@app.get("/api/history")
def get_history():
    if not os.path.exists(HISTORY_FILE):
        return []
    with open(HISTORY_FILE, newline="", encoding="utf-8") as f:
        history = list(csv.DictReader(f))
        return [
            {
                "name": item["product_name"],
                "type": item["type"],
                "change": int(item["change"]),
                "created_at": item["time"]
            }
            for item in history
        ]

# -------------------- API: FULL INVENTORY --------------------
@app.get("/api/inventory")
def full_inventory():
    inventory = read_inventory()
    return [
        {
            "name": item["product_name"],
            "category": item["category"],
            "stock": int(item["current_stock"]),
            "min_limit": int(item["min_limit"])
        }
        for item in inventory
    ]

# -------------------- API: REORDER LEVELS --------------------
@app.get("/api/reorder-levels")
def get_reorder_levels():
    inventory = read_inventory()
    return [
        {
            "product_name": item["product_name"],
            "category": item["category"],
            "current_stock": int(item["current_stock"]),
            "min_limit": int(item["min_limit"])
        }
        for item in inventory
    ]

# -------------------- API: PRODUCTS --------------------
@app.get("/api/products")
def get_products():
    inventory = read_inventory()
    return [
        {
            "id": i,
            "name": item["product_name"]
        }
        for i, item in enumerate(inventory)
    ]

# -------------------- API: PRODUCT BY ID --------------------
@app.get("/api/product/{product_id}")
def get_product(product_id: int):
    inventory = read_inventory()
    if product_id < 0 or product_id >= len(inventory):
        raise HTTPException(status_code=404, detail="Product not found")
    item = inventory[product_id]
    return {
        "name": item["product_name"],
        "category": item["category"],
        "current_stock": int(item["current_stock"]),
        "min_limit": int(item["min_limit"])
    }
