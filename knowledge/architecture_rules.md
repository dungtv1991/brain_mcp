# 🏗️ KHLC-Mobile Architecture & UI Standards

## 🚨 0. BẮT BUỘC: GIAO THỨC TRUY VẤN BỘ NÃO (BRAIN FIRST PROTOCOL)
Trước khi thực hiện bất kỳ yêu cầu sửa code, phân tích hay tạo mới nào, AI **PHẢI** thực hiện các bước sau:
1. **Truy vấn Screen Map:** Đọc `business_logic.md` để hiểu luồng nghiệp vụ của màn hình/module liên quan.
2. **Truy vấn Code Standard:** Đọc file này (`architecture_rules.md`) để đảm bảo tuân thủ quy tắc đặt tên và cấu trúc Model/Entity.
3. **Truy vấn UI Standard:** Tham chiếu phần UI bên dưới để nắm vững AliasColor, AppStyle và KHLCSpacing (Bắt buộc khi code UI).
4. **Đối chiếu thực tế:** Chỉ sau khi nắm rõ "Lý thuyết" từ Bộ não, mới được phép đọc code thực tế để "Thực hành".

---

## 🏛 1. Kiến trúc Tổng thể (Core Arch)
- **Kiến trúc:** Feature-first. Code nằm trong `lib/src/features/`.
- **Phân lớp:** Tách biệt 3 lớp: Presentation (UI/Bloc), Domain (Entities), Data (Models/DataSources/Repos).
- **Hệ thống Plugin:** Sử dụng `flutter_modular` để Dependency Injection (DI) và Routing.

---

## 🏷 2. Quy tắc Đặt tên (Naming Rules)
- **Class:** `PascalCase` (vd: `BrandItemWidget`).
- **Biến/Hàm:** `camelCase` (vd: `getBrandList()`).
- **Hệ thống Hậu tố (Naming Convention):**
  - Chấp nhận song song 2 cách đặt tên: **Dấu chấm (`.`)** (Legacy/Standard) hoặc **Dấu gạch dưới (`_`)** (New/SnakeCase).
  - **Widget:** `.widget.dart` hoặc `_widget.dart`.
  - **Screen/View:** `.screen.dart`, `.view.dart` hoặc `_view.dart`, `_screen.dart`.
  - **Model:** `.model.dart` hoặc `_model.dart`.
  - **Entity:** `.entity.dart` hoặc `_entity.dart`.
  - **UseCase:** `.usecase.dart` hoặc `_usecase.dart`.
  - **Repository:** `.repository.dart` hoặc `_repository.dart`.

---

## 🏗 3. Mẫu Thiết kế Model & Entity (Modeling Pattern)
### ✅ Entity (Lớp Domain)
- **Bắt buộc:** Phải kế thừa `Equatable`. Constructor `const`, thuộc tính `final`.
- **Logic:** Không chứa Json annotations.

### ✅ Model (Lớp Data)
- **Bắt buộc:** Phải kế thừa Entity tương ứng.
- **Annotation:** Sử dụng `@JsonSerializable(createToJson: false)`.
- **Quy tắc List:** Bắt buộc dùng kiểu Model cho các List lồng nhau (vd: `List<ProductModel>`).

---

## 🎨 4. Hệ thống Màu sắc (Design Tokens - Colors)
**TUYỆT ĐỐI KHÔNG** sử dụng mã màu cứng. Luôn dùng `AliasColor` hoặc `NeutralColor`.

### 🗂 Bảng đối chiếu Figma-to-Code Mapping
| Hex Code (Design) | Color Name (Core) | Code Property (Alias) | Vai trò |
| :--- | :--- | :--- | :--- |
| `#FFFFFF` | `NeutralColor.white` | `AliasColor.background.white` | Nền trắng chủ đạo |
| `#020B27` | `NeutralColor.gray10` | `AliasColor.text.primary` | Văn bản chính, tiêu đề |
| `#1250DC` | `PrimaryColor.blue5` | `AliasColor.text.link` | Màu nhấn thương hiệu |
| `#D92D20` | `ErrorColor.red8` | `AliasColor.semantic.error` | Thông báo lỗi |

---

## ✍️ 5. Hệ thống Kiểu chữ (Typography - AppStyle)
**Bắt buộc** sử dụng class `AppStyle` với các biến thể `bold`, `semi`, `medium`, `regular`.

| Style Class | Font Size | Cách dùng |
| :--- | :--- | :--- |
| `Title1` | 36px | Màn hình giới thiệu |
| `Heading1` | 24px | Tiêu đề nhóm nội dung cấp 1 |
| `Body1` | 16px | Văn bản nội dung (mặc định) |
| `Label1` | 16px | Text trong Buttons, Labels |

---

## 📏 6. Bố cục & Khoảng cách (Layout & Spacing)
Sử dụng **`KHLCSpacing`** thay cho `SizedBox` và `EdgeInsets`.
- **Vertical/Horizontal Spacing:** `KHLCSpacing.small16.verticalSpacing`.
- **Padding:** `KHLCSpacing.small16.paddingAll`.

---
*Cập nhật lần cuối: 02/04/2026*
