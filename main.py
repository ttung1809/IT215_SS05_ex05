from fastapi import FastAPI, HTTPException, status

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "is_active": True},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "is_active": True},
    {"id": 3, "code": "SP003", "name": "Monitor", "price": 2500000, "is_active": False}
]


@app.delete("/products/{product_id}")
def deactivate_product(product_id: int):
    # Tìm sản phẩm
    product = None
    for item in products:
        if item["id"] == product_id:
            product = item
            break

    # Không tìm thấy sản phẩm
    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    # Sản phẩm đã ngừng kinh doanh
    if not product["is_active"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Product already inactive"
        )

    # Ngừng kinh doanh
    product["is_active"] = False

    return {
        "message": "Product deactivated successfully",
        "data": product
    }