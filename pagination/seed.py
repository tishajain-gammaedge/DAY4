
from database import SessionLocal, engine, Base
from models import Product

# Create database tables if they don't exist
Base.metadata.create_all(bind=engine)

# Create database session
db = SessionLocal()

try:
    # Avoid inserting duplicate sample data
    existing_products = db.query(Product).count()

    if existing_products > 0:
        print("Products already exist. Skipping seed.")
    else:
        products = []

        for i in range(1, 101):
            product = Product(
                name=f"Product {i}",
                description=f"This is the description of product {i}",
                price=100 * i,
                category="Electronics" if i % 2 == 0 else "Accessories"
            )

            products.append(product)

        db.add_all(products)
        db.commit()

        print("100 products inserted successfully!")

finally:
    db.close()
