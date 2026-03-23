# fastapi-fashion-store
🛍️ TrendZone Fashion Store API
A robust FastAPI backend designed for a modern fashion retail platform. This project was developed as a final assignment for the FastAPI Internship Training, covering core backend concepts including CRUD operations, Pydantic validation, complex business logic, and advanced data filtering.

🚀 Features
👕 Product Management (Day 1, 4 & 6)
Inventory Control: Full CRUD support to add, update, and delete clothing items.

Advanced Search: Case-insensitive search across names, brands, and categories.

Smart Filtering: Filter products by category, brand, price range, and stock availability.

Pagination & Sorting: Efficiently browse large catalogs with page-based results and price sorting.

🛒 Order & Cart System (Day 2, 3 & 5)
Pydantic Validation: Strict data validation for customer orders, including size and quantity checks.

Pricing Engine: Automated calculation of subtotals, gift wrap charges, and bulk discounts.

Season Sales: Toggleable 15% store-wide discount logic.

Checkout Workflow: A multi-item shopping cart system to process complex transactions.

🛠️ Business Logic (Day 3 & 5)
Safe Deletion: Prevents removal of products that have an existing order history.

Price Segmentation: Automatically categorizes items into Budget, Premium, or Luxury segments.

Bulk Updates: Patch-based endpoint to apply discounts to entire categories at once.

🛠️ Tech Stack
Framework: FastAPI

Validation: Pydantic

Server: Uvicorn

Documentation: Swagger UI (OpenAPI)

🏁 Getting Started
1. Prerequisites
Python 3.8+

Pip (Python package manager)

2. Installation
Bash
# Clone the repository
git clone https://github.com/your-username/fashion-store-fastapi.git

# Navigate to project folder
cd fashion-store-fastapi

# Install dependencies
pip install fastapi uvicorn
3. Running the Server
Bash
uvicorn main:app --reload
Once started, navigate to http://127.0.0.1:8000/docs to test all 20 endpoints via the interactive Swagger UI.

📂 Project Structure
main.py: Contains the FastAPI application, Pydantic models, and all 20 question implementations.

README.md: Project documentation.

👨‍💻 Author
Avinash FastAPI Intern

💡 Project Completion Note
This project satisfies all 20 core requirements of the Final Project Assignment, ranging from basic GET endpoints to complex combined search/sort/pagination logic.
