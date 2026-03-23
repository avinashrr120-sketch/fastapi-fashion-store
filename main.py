from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import List, Optional

app = FastAPI()

# Q2: Initial Product Data
products = [
    {"id": 1, "name": "Classic White Shirt", "brand": "TrendCo", "category": "Shirt", "price": 1200, "sizes_available": ["S", "M", "L"], "in_stock": True},
    {"id": 2, "name": "Slim Fit Jeans", "brand": "DenimX", "category": "Jeans", "price": 2500, "sizes_available": ["30", "32", "34"], "in_stock": True},
    {"id": 3, "name": "Running Shoes", "brand": "Speed", "category": "Shoes", "price": 4000, "sizes_available": ["8", "9", "10"], "in_stock": False},
    {"id": 4, "name": "Summer Floral Dress", "brand": "Vogue", "category": "Dress", "price": 1800, "sizes_available": ["M", "L"], "in_stock": True},
    {"id": 5, "name": "Leather Biker Jacket", "brand": "Rough", "category": "Jacket", "price": 5500, "sizes_available": ["L", "XL"], "in_stock": True},
    {"id": 6, "name": "Cotton Polo Shirt", "brand": "TrendCo", "category": "Shirt", "price": 900, "sizes_available": ["S", "M"], "in_stock": True},
]

# Q1: Home Route
@app.get("/")
def home():
    return {"message": "Welcome to TrendZone Fashion Store"}

# Q2: List All Products
@app.get("/products")
def get_products():
    return {
        "products": products,
        "total": len(products),
        "in_stock_count": len([p for p in products if p["in_stock"]])
    }

# Q5: Products Summary
@app.get("/products/summary") 
def get_summary():
    brands = list(set([p["brand"] for p in products]))
    categories = {}
    for p in products:
        cat = p["category"]
        categories[cat] = categories.get(cat, 0) + 1
        
    return {
        "total_products": len(products),
        "in_stock_count": len([p for p in products if p["in_stock"]]),
        "out_of_stock_count": len([p for p in products if not p["in_stock"]]),
        "unique_brands": brands,
        "category_breakdown": categories
    }

@app.get("/products/search")
def search_products(
    category: Optional[str] = None, 
    brand: Optional[str] = None, 
    max_price: Optional[int] = None,
    in_stock: Optional[bool] = None
):
    # Start with the full list of products
    results = products.copy()

    # 1. Filter by Category (Safe check for None)
    if category is not None:
        results = [p for p in results if p["category"].lower() == category.lower()]

    # 2. Filter by Brand
    if brand is not None:
        results = [p for p in results if p["brand"].lower() == brand.lower()]

    # 3. Filter by Price (Ensuring it handles integers)
    if max_price is not None:
        results = [p for p in results if p["price"] <= max_price]

    # 4. Filter by Stock (Explicitly check 'is not None' for booleans)
    if in_stock is not None:
        results = [p for p in results if p["in_stock"] == in_stock]

    return {
        "total_found": len(results),
        "results": results
    }
@app.get("/products/page")
def get_paginated_products(page: int = 1, limit: int = 2):
    # Q18: Calculate start and end indexes
    start = (page - 1) * limit
    end = start + limit
    
    sliced_results = products[start:end]
    
    # Calculate total pages (math required by Q18)
    import math
    total_pages = math.ceil(len(products) / limit)
    
    return {
        "page": page,
        "limit": limit,
        "total_items": len(products),
        "total_pages": total_pages,
        "results": sliced_results
    }


# Q3: Get Product by ID
@app.get("/products/{product_id}") 
def get_product_by_id(product_id: int):
    for p in products:
        if p["id"] == product_id:
            return p
    return {"error": "Product not found"}

# Q6: Order Request Model
class OrderRequest(BaseModel):
    customer_name: str = Field(..., min_length=2)
    product_id: int = Field(..., gt=0)
    size: str = Field(..., min_length=1)
    quantity: int = Field(..., gt=0, le=10)
    delivery_address: str = Field(..., min_length=10)
    gift_wrap: bool = False
    season_sale: bool = False  # Needed for Q9 later

# Q7: Helper Functions (Plain Python - No Decorators)
def find_product(product_id: int):
    for p in products:
        if p["id"] == product_id:
            return p
    return None

def calculate_order_total(price: int, quantity: int, gift_wrap: bool):
    base_total = price * quantity
    wrap_charge = (50 * quantity) if gift_wrap else 0
    
    # Q7: Apply 5% bulk discount if quantity >= 5
    bulk_discount = 0
    if quantity >= 5:
        bulk_discount = base_total * 0.05
        
    final_total = base_total + wrap_charge - bulk_discount
    return {
        "base_total": base_total,
        "wrap_charge": wrap_charge,
        "bulk_discount": bulk_discount,
        "final_total": final_total
    }

# Create an empty list and counter for orders as per Q4
orders = []
order_counter = 1

# Q4: Initializing the Global Order Store
# This list will hold all the order dictionaries created via the POST route
orders = []

# This counter ensures every order gets a unique ID automatically
order_counter = 1

@app.get("/orders")
def get_all_orders():
    """
    Q4: Retrieve all fashion store orders.
    Returns the full list of orders and a summary count.
    """
    return {
        "orders": orders,
        "total_orders_placed": len(orders),
        "status": "success"
    }

class OrderRequest(BaseModel):
    customer_name: str = Field(..., min_length=2)
    product_id: int = Field(..., gt=0)
    size: str = Field(..., min_length=1)
    quantity: int = Field(..., gt=0, le=10)
    delivery_address: str = Field(..., min_length=10)
    gift_wrap: bool = False
    season_sale: bool = False  

    # Helper to find a product by ID
def find_product(product_id: int):
    for p in products:
        if p["id"] == product_id:
            return p
    return None

# Helper to calculate totals with discounts
def calculate_order_total(price: int, quantity: int, gift_wrap: bool, season_sale: bool):
    base_total = price * quantity
    
    # Q9: Apply 15% Season Sale Discount first
    sale_discount = (base_total * 0.15) if season_sale else 0
    subtotal = base_total - sale_discount
    
    # Gift wrap charge (₹50 per item)
    wrap_charge = (50 * quantity) if gift_wrap else 0
    
    # Q7: Apply 5% Bulk Discount if quantity >= 5 (calculated on subtotal)
    bulk_discount = (subtotal * 0.05) if quantity >= 5 else 0
    
    final_total = subtotal + wrap_charge - bulk_discount
    
    return {
        "base_total": base_total,
        "sale_discount": sale_discount,
        "bulk_discount": bulk_discount,
        "wrap_charge": wrap_charge,
        "final_total": round(final_total, 2)
    }

@app.post("/orders")
def create_order(request: OrderRequest):
    global order_counter
    
    # 1. Check if product exists
    product = find_product(request.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # 2. Check stock status
    if not product["in_stock"]:
        raise HTTPException(status_code=400, detail="Product is out of stock")
    
    # 3. Q8: Validate Size
    if request.size not in product["sizes_available"]:
        raise HTTPException(
            status_code=400, 
            detail=f"Size {request.size} unavailable. Choose: {product['sizes_available']}"
        )
    
    # 4. Q9: Calculate pricing using the helper
    pricing = calculate_order_total(
        product["price"], 
        request.quantity, 
        request.gift_wrap, 
        request.season_sale
    )
    
    # 5. Create the order record
    new_order = {
        "order_id": order_counter,
        "customer": request.customer_name,
        "item": product["name"],
        "size": request.size,
        "quantity": request.quantity,
        "bill_details": pricing,
        "status": "confirmed"
    }
    
    orders.append(new_order)
    order_counter += 1
    return new_order

# Q10: Filter Logic Helper (Plain Python)
def filter_products_logic(category: str = None, brand: str = None, max_price: int = None):
    filtered = products
    
    if category is not None:
        filtered = [p for p in filtered if p["category"].lower() == category.lower()]
    
    if brand is not None:
        filtered = [p for p in filtered if p["brand"].lower() == brand.lower()]
        
    if max_price is not None:
        filtered = [p for p in filtered if p["price"] <= max_price]
        
    return filtered

# Updated Q10: Filter Endpoint

# Q11: New Product Model
class ProductCreate(BaseModel):
    id: int = Field(..., gt=0)
    name: str = Field(..., min_length=2)
    brand: str = Field(..., min_length=2)
    category: str = Field(..., min_length=2)
    price: int = Field(..., gt=0)
    sizes_available: List[str]
    in_stock: bool = True

@app.post("/products")
def add_product(new_item: ProductCreate):
    # Q11: Check for duplicate ID
    for p in products:
        if p["id"] == new_item.id:
            raise HTTPException(status_code=400, detail="Product with this ID already exists")
    
    # Convert Pydantic model to dictionary and add to list
    products.append(new_item.model_dump())
    return {"message": "Product added successfully", "product": new_item}

# Q12: Update Model (All fields optional so you can update just one)
class ProductUpdate(BaseModel):
    price: Optional[int] = None
    in_stock: Optional[bool] = None
    sizes_available: Optional[List[str]] = None

@app.put("/products/{product_id}")
def update_product(product_id: int, update_data: ProductUpdate):
    product = find_product(product_id) # Uses the helper from Q7
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Update only the fields provided in the request
    if update_data.price is not None:
        product["price"] = update_data.price
    if update_data.in_stock is not None:
        product["in_stock"] = update_data.in_stock
    if update_data.sizes_available is not None:
        product["sizes_available"] = update_data.sizes_available
        
    return {"message": f"Product {product_id} updated", "updated_product": product}

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    # 1. Use the helper to find the product object
    product = find_product(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # 2. Safety Check: Ensure 'orders' list exists and use exact keys
    # Match the key name you used in your POST /orders route (e.g., "product_name")
    has_history = any(
        order.get("product_name") == product.get("name") 
        for order in orders
    )
    
    # 3. Business Rule from Assignment
    if has_history:
        raise HTTPException(
            status_code=400, 
            detail="Cannot delete product: It has existing order history."
        )
    
    # 4. Perform the deletion
    products.remove(product)
    return {"message": f"Product {product_id} deleted successfully"}

# Q14: Define the Cart Models
class CartItem(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)
    size: str

class CartRequest(BaseModel):
    customer_name: str
    items: List[CartItem]  # This is the "List of Objects" required by Q14

@app.post("/cart/checkout")
def process_cart_checkout(cart: CartRequest):
    processed_items = []
    grand_total = 0
    
    for item in cart.items:
        product = find_product(item.product_id)
        if product and product["in_stock"]:
            # Check if size is valid
            if item.size in product["sizes_available"]:
                subtotal = product["price"] * item.quantity
                grand_total += subtotal
                processed_items.append({
                    "name": product["name"],
                    "quantity": item.quantity,
                    "subtotal": subtotal
                })
    
    return {
        "customer": cart.customer_name,
        "items_confirmed": processed_items,
        "grand_total": grand_total,
        "status": "Order Placed"
    }

# Q15: Plain Python Logic Helper
def get_price_segment(price: int):
    if price < 1500:
        return "Budget-Friendly"
    elif 1500 <= price <= 4000:
        return "Premium"
    else:
        return "Luxury / Designer"

@app.get("/products/{product_id}/segment")
def get_product_segment(product_id: int):
    product = find_product(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Call the Q15 helper
    segment = get_price_segment(product["price"])
    
    return {
        "product_name": product["name"],
        "price": product["price"],
        "category": segment
    }

# Q16: Logic Helper for Case-Insensitive Search
def case_insensitive_search(query: str):
    query = query.lower()
    return [
        p for p in products 
        if query in p["name"].lower() or query in p["brand"].lower()
    ]

@app.get("/products/search/advanced")
def advanced_search(q: str = Query(..., min_length=3)):
    results = case_insensitive_search(q)
    return {"query": q, "results": results, "count": len(results)}

@app.get("/products/sort/price")
def get_sorted_products(descending: bool = True):
    # Sorts the products list based on price
    sorted_list = sorted(products, key=lambda x: x["price"], reverse=descending)
    return {
        "order": "High to Low" if descending else "Low to High",
        "results": sorted_list
    }


# Q19: Logic Helper for Size Filtering
def filter_by_size(size_query: str):
    return [p for p in products if size_query.upper() in p["sizes_available"]]

@app.get("/products/filter/size")
def get_products_by_size(size: str):
    results = filter_by_size(size)
    return {
        "requested_size": size.upper(),
        "count": len(results),
        "products": results
    }
# Q20: Logic Helper (Plain Python)
def apply_category_discount(category_name: str, discount_percentage: int):
    updated_count = 0
    for p in products:
        if p["category"].lower() == category_name.lower():
            # Calculate new price
            discount_amount = p["price"] * (discount_percentage / 100)
            p["price"] = int(p["price"] - discount_amount)
            updated_count += 1
    return updated_count

@app.patch("/products/bulk-discount/{category}")
def bulk_discount(category: str, discount_percent: int = Query(..., gt=0, lt=100)):
    """
    Q20: Apply a percentage discount to every product in a specific category.
    Example: Lower all 'Shoes' prices by 10%.
    """
    count = apply_category_discount(category, discount_percent)
    
    if count == 0:
        raise HTTPException(
            status_code=404, 
            detail=f"No products found in category '{category}'"
        )
        
    return {
        "message": f"Successfully applied {discount_percent}% discount to {count} items.",
        "category_updated": category,
        "items_affected": count
    }