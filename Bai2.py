# Code lỗi từ đề bài
# from fastapi import FastAPI
# app = FastAPI()
# orders = [
#     {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
#     {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
#     {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
#     {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
# ]
# @app.get("/orders/status/{status}")
# def get_orders_by_status(status: str):
#     return orders

# 1. Endpoint hiện tại có Path Parameter
# 2. Path Parameter trong bài này là {status}
# 3. Khi gọi /orders/status/pending, biến status nhận giá trị spending
# 4. API hiện tại trả về sai dữ liệu là do bên trên Endpoint có path parameters nhưng phần hàm xử lý
# chưa chính xác, mình truyền vào status nhung lại không tìm những status nào là spending mà lại trả về luôn
# cả danh sách nên khi in nó bị hiển thị hết cả danh sách
# 5. Dòng code bị sai là dòng trả về cuối cùng

# Sửa code
from fastapi import FastAPI
app = FastAPI()
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]
@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    list_order = []
    
    list_status = ["pending", "paid", "cancelled"]
    if status not in list_status:
        return {
            "message": "Trang thai khong hop le"
        }
    
    for order in orders:
        if order["status"] == status:
            list_order.append(order)
    if list_order:
        return {
            "data": list_order
        }
    else:
        return {
            "message": "Không tìm thấy"
        }
