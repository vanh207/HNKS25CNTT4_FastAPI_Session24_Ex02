from fastapi import FastAPI
from middlewares.rbac import FlashMoveRBACMiddleware
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()
app.add_middleware(FlashMoveRBACMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://driver.flashmove.io", 
        "https://hub.flashmove.io"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH"],
    allow_headers=["Content-Type", "X-Role-Identity"]
)


@app.post("/api/v1/orders/assign")
def assign_order():
    return {"message": "Đơn hàng đã được gán thành công (Quyền: DISPATCHER)."}

@app.patch("/api/v1/orders/status")
def update_status():
    return {"message": "Cập nhật trạng thái đơn hàng thành công (Quyền: DISPATCHER, DRIVER)."}

@app.get("/api/v1/orders/track")
def track_order():
    return {"message": "Thông tin chi tiết tiến trình đơn hàng (Quyền: ALL)."}