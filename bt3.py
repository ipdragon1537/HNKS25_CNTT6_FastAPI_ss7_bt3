"""
================================================================================
PHẦN 1: BÁO CÁO PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
================================================================================
* Cấu trúc I/O:
  - Input: JSON gồm `product_id` (int) và `quantity` (int).
  - Output thành công (201): Thông tin đơn hàng kèm kho đã trừ.
  - Output thất bại (400): Thông báo lỗi tương ứng với từng bẫy dữ liệu.

* Các bước xử lý:
  1. Kiểm tra quantity <= 0 -> Lỗi 400 ("Số lượng mua phải lớn hơn 0").
  2. Tìm sản phẩm trong list -> Không thấy -> Lỗi 404.
  3. Kiểm tra quantity > stock -> Lỗi 400 ("Sản phẩm không đủ số lượng trong kho").
  4. Trừ kho, thêm vào orders_db, trả về HTTP 201.
"""
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
app = FastAPI()
products_db = [
    {"id": 101, "name": "Bàn phím cơ", "stock": 5, "price": 1200000.0},
    {"id": 102, "name": "Chuột Gaming", "stock": 2, "price": 600000.0}
]
orders_db = []
class OrderRequest(BaseModel):
    product_id: int
    quantity: int
@app.post("/orders", status_code=status.HTTP_201_CREATED)
def create_order(order: OrderRequest):
    if order.quantity <= 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Số lượng mua phải lớn hơn 0")
    product = next((p for p in products_db if p["id"] == order.product_id), None)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sản phẩm không tồn tại")
    if order.quantity > product["stock"]:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Sản phẩm không đủ số lượng trong kho")
    product["stock"] -= order.quantity
    new_order = {
        "id": len(orders_db) + 1,
        "product_id": order.product_id,
        "quantity": order.quantity,
        "total_price": order.quantity * product["price"]
    }
    orders_db.append(new_order)
    return new_order