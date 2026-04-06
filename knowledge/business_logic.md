# Granular Screen Business Logic Map (X-Ray)

## 🛒 MODULE: KHLC-CART
### 🚩 Screen: `CartConfirmView`
- **BLoCs:** `ShoppingCartBloc`, `CartDeliveryPromissingBloc`, `OtcBloc`, `CreatingOrderBloc`.
- **Triggers:** `SetDeliveryMethod`, `ConfirmCart`.
- **Rules:** 
  - OTC Logic: Có thuốc OTC -> Phải qua `OtcBloc` lấy info user.
  - Ship Fee: Nhận tại nhà thuốc -> Phí ship = 0.

## 📦 MODULE: KHLC-PRODUCT
### 🚩 Screen: `ProductDetailView`
- **BLoCs:** `CommentBloc`, `LongDescriptionBloc`.
- **Rules:**
  - **Consultancy Mode:** Nếu true -> Ẩn giá & nút mua.
  - **Flash Sale:** Ưu tiên load giá Flash Sale thay vì giá thường.
  - **Ingredient Formatting (DSIP-632):** Tự động chèn biến `${ingredientFor}` từ PIM vào đầu danh sách thành phần.
- **Mapping:** `short-description` -> "Đặc điểm nổi bật", `ingredient` -> "Thành phần".

## 💳 MODULE: KHLC-PAYMENT
### 🚩 Screen: `PaymentMethodsPage`
- **Rules:** 
  - Vô hiệu hóa COD nếu đơn hàng chứa Flash Sale.
  - **VNPay SDK:** Lắng nghe kết quả từ App ví qua `registerHandler()`.

## 🏠 MODULE: HOME (SHELL)
### 🚩 Screen: `HomeView`
- **Triggers:** `onRefresh` gọi `HomeFetchDataService.fetchAll()`.
- **Rules:** Dynamic Background lấy từ `GlobalConfigBloc.backgroundUrl`.

## 📊 MODULE: DASHBOARD
### 🚩 Screen: `DashboardPage`
- **LiteApp Mode:** Nếu data onboarding có `liteAppConfigure` -> Chuyển sang Lite mode.
- **Services:** Chạy nền `AsynchronousServices` (HomeData, Connection, Counter).

---
*Cập nhật lần cuối: 02/04/2026 - Sync Dashboard & Long Description Logic*
