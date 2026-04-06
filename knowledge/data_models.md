# 🔄 KHLC-Mobile Data Flow & Model Mapping

## 🛍️ 1. Luồng Sản phẩm & Đơn hàng (Product to Order Flow)
Luồng đi: **Product Module** ➡️ **Cart Module** ➡️ **Payment Module**

### A. Giai đoạn: Xem Sản phẩm (ProductDetailEntity)
*   `sku`: Mã định danh sản phẩm.
*   `units`: Danh sách đơn vị tính (`ProductPriceEntity`).
*   `isPrescription`: Flag thuốc kê đơn (Nếu `true` sẽ chặn mua nhanh).

### B. Giai đoạn: Chốt đơn (PaymentMethodsArgs / ItemParams)
Dữ liệu được "thu gọn" thành `ItemParams`: `sku`, `quantity`, `price`, `unitCode`.

### C. Giai đoạn: Thanh toán (OrderCreatedInfo)
*   `orderCode`: Mã đơn hàng.
*   `paymentCode`: Mã giao dịch thanh toán.
*   `paymentLink`: Link thanh toán (VNPay/Momo).

---

## 🏦 2. DATA MODEL MAPPING - MODULES

### 🛒 KHLC-PRODUCT
#### 📄 `ProductDetailEntity`
- **Identifier:** `ProductDetailEntity`
- **Key Fields:** `sku`, `name`, `ingredientFor` (Ticket DSIP-632), `ingredient`, `units`, `basicInfo`.

#### 📄 `ProductPriceEntity`
- **Key Fields:** `unitCode`, `unitName`, `price`, `isInventory`.

### 🛒 KHLC-CART
#### 📄 `CartEntity`
- **Key Fields:** `cart` (List item đã chọn), `priceInfoEntity`, `policy` (Restrict policy).

#### 📄 `CartItemEntity`
- **Key Fields:** `product`, `quantity`, `currentUnit`, `isSelected`.

### 📦 KHLC-ORDER
#### 📄 `OrderDetailEntity`
- **Key Fields:** `orderCodeDisplay`, `orderStatusEntity`, `shipment`, `products`, `payment`.

### 💳 KHLC-PAYMENT
#### 📄 `OrderCreatedInfo`
- **Key Fields:** `orderCode`, `paymentLink`, `qrInfo`.

---

| Model Gốc | Module Đích | Model Chuyển hóa | Key Fields mapping |
| :--- | :--- | :--- | :--- |
| `ProductDetailEntity` | Cart | `CartItem` | `sku`, `selectUnit.unitCode`, `price` |
| `CartEntity` | Payment | `PaymentMethodsArgs` | `items`, `orderCode`, `promotionInfos` |

---
> [!TIP]
> Khi cần code một tính năng "Mua ngay" từ màn hình chi tiết sản phẩm, hãy đảm bảo map đúng `sku` và `unitCode` từ `ProductDetailEntity` sang `ItemParams` của `PaymentMethodsArgs`.
