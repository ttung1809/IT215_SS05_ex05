## Phần 1. Luồng dữ liệu

Khi client gửi request:

```http
DELETE /products/{product_id}
```

hệ thống sẽ xử lý theo các bước:

1. Nhận `product_id` từ Path Parameter.
2. Tìm sản phẩm trong danh sách `products`.
3. Nếu không tìm thấy sản phẩm → trả về **404 Not Found**.
4. Nếu sản phẩm đã có `is_active = False` → trả về **400 Bad Request** với thông báo `"Product already inactive"`.
5. Nếu sản phẩm đang hoạt động (`is_active = True`) → cập nhật `is_active = False`.
6. Trả về thông báo ngừng kinh doanh thành công cùng thông tin sản phẩm sau khi cập nhật.

---

# Phần 2. Source code FastAPI

```python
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
```

---

# Kiểm thử

### Trường hợp 1: Sản phẩm tồn tại và đang active

**Request**

```http
DELETE /products/1
```

**Response**

```json
{
    "message": "Product deactivated successfully",
    "data": {
        "id": 1,
        "code": "SP001",
        "name": "Keyboard",
        "price": 500000,
        "is_active": false
    }
}
```

---

### Trường hợp 2: `product_id` không tồn tại

**Request**

```http
DELETE /products/999
```

**Response**

```json
{
    "detail": "Product not found"
}
```

Status Code: **404 Not Found**

---

### Trường hợp 3: Sản phẩm đã inactive

**Request**

```http
DELETE /products/3
```

**Response**

```json
{
    "detail": "Product already inactive"
}
```

Status Code: **400 Bad Request**

---

### Đáp ứng yêu cầu
