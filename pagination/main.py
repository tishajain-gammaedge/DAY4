
from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from models import Product

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Pagination Learning Project",
    description="Learning different pagination techniques using FastAPI",
    version="1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to the Pagination Learning Project!"
    }


@app.get("/products")
def get_products(
    limit: int = Query(default=10, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    products = (
        db.query(Product)
        .order_by(Product.id)
        .offset(offset)
        .limit(limit)
        .all()
    )

    return {
        "limit": limit,
        "offset": offset,
        "products_returned": len(products),
        "products": products
    }



#cursor based pagination

@app.get("/products/page")
def get_products_by_page(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    # Calculate offset
    offset = (page - 1) * size

    # Fetch products
    products = (
        db.query(Product)
        .order_by(Product.id)
        .offset(offset)
        .limit(size)
        .all()
    )

    # Get total number of products
    total_products = db.query(Product).count()

    # Calculate total number of pages
    total_pages = (total_products + size - 1) // size

    return {
        "page": page,
        "size": size,
        "total_products": total_products,
        "total_pages": total_pages,
        "products_returned": len(products),
        "products": products
    }
