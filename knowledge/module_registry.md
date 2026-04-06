# 📑 KHLC GLOBAL MODULES - REGISTRY & USECASES

## 🗺️ 1. Inter-Module Dependency Map
| Module Nghiệp vụ | Package/Module | Route Gốc | Ràng buộc (Guard) |
| :--- | :--- | :--- | :--- |
| **Authentication** | `AuthModule` | `/auth` | - |
| **Profile** | `ProfileModule` | `/profile` | - |
| **Cart** | `ShoppingCartModule` | `/cart` | - |
| **Product** | `ProductModule` | `/product` | - |
| **Order History** | `KHLCOrderModule` | `/historyOrders` | `AuthenticationGuard` |

### 🛠️ Cơ chế giao tiếp đặc trưng:
1. **Direct Import:** `khlc-cart` ➡️ `khlc-payment`.
2. **Modular Inject:** Các module lấy logic qua `Modular.get<T>()`.

---

## 📑 2. Global Module Index (Capabiliites)
- **খhlc-core:** Utilities (`AppEncryptor`, `TextUtils`), Address & Calendar.
- **khlc-authentication:** Identity (`TokenUseCase`), Social Login.
- **khlc-product:** Shopping logic, Brand search, Flash Sale.
- **khlc-cart:** Manage cart items, Reorder logic.
- **khlc-order:** Tracking history, Order creation.
- **khlc-payment:** Cards management, QR payments.

---

## 🧠 3. UseCase Registry (Business Motors)

| UseCase Name | Input | Output | Purpose |
| :--- | :--- | :--- | :--- |
| `GetProductDetailUseCase` | `sku` | `ProductDetailEntity` | Lấy info sản phẩm. |
| **`AddProductsToCartUseCase`** | `sku`, `unitCode` | `CartEntity` | Thêm sản phẩm vào giỏ. |
| **`BuyNowProdsListUseCase`** | `List<ItemParams>` | `PaymentMethodsArgs` | Luồng "Mua ngay". |
| **`CheckPaymentStatusUseCase`**| `orderCode` | `PaymentStatus` | Kiểm tra trạng thái đơn. |
| **`AppLoginUseCase`** | `phone`, `otp` | `UserInfo` | Login & Sync data. |

---
> [!IMPORTANT]
> Luôn sử dụng UseCase thay vì gọi trực tiếp Repository. Inject UseCase thông qua hàm `Modular.get<T>()`.
