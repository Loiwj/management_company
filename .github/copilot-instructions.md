# Company Management Web App — Repository Instructions

Mục tiêu: xây dựng web app nội bộ quản lý mua bán, kho, hóa đơn, thu chi, tài sản. Dữ liệu nằm trên **SQL Server Express** (khuyến nghị) hoặc MySQL. Access chỉ còn vai trò client phụ (nếu cần).

---

## 1) YÊU CẦU NGHIỆP VỤ (BUSINESS REQUIREMENTS)

### Phạm vi
- Quản lý:
  - Nhập / Xuất / Chuyển kho (StockMoves)
  - Đơn mua (PurchaseOrders + Lines)
  - Đơn bán (SalesOrders + Lines)
  - Hóa đơn (Invoices + Lines)
  - Thanh toán (Payments)
  - Chi phí (Expenses + Categories)
  - Tài sản (Assets)
- Báo cáo:
  - Tồn kho theo kho (Stock On Hand)
  - Giá trị tồn kho (Stock Valuation)
  - Dòng tiền theo tháng (Cashflow Monthly)
- Đa người dùng, có đăng nhập và phân quyền (Admin, Warehouse, Accounting, Sales).
- 2 ngôn ngữ: **vi** và **en**. Toàn bộ UI phải hỗ trợ i18n.

### Không nằm trong phạm vi (non-goals)
- Không xây dựng kế toán tổng hợp/khấu hao chuẩn IFRS/VAAS.
- Không xây dựng WMS/route tối ưu vận chuyển.
- Không cần mobile app native.

---

## 2) CÔNG NGHỆ & KIẾN TRÚC

- **Backend**: Python **Django** 4.x (hoặc 3.x).
- **ORM**: Django ORM.
- **DB**:
  - Mặc định: **SQL Server Express** (khuyên dùng) qua `django-mssql-backend` + `pyodbc`.
  - Tuỳ chọn: **MySQL** qua `mysqlclient`.
- **Frontend**: Django Admin cho MVP. Có thể thêm template Bootstrap (Django templates) cho các trang portal.
- **Auth**: Django auth + nhóm quyền (RBAC).
- **i18n**: Django translation (`gettext`), file `locale/vi` và `locale/en`.
- **Charts**: Chart.js (render qua template), dữ liệu lấy từ view API (JSON) hoặc trực tiếp từ view.
- **Export**: CSV/Excel (dùng `pandas`/`tablib` hoặc Django Admin actions).
- **REST (optional)**: Django REST Framework nếu cần API cho WordPress/portal.

### Cấu trúc thư mục gợi ý
company/
settings.py
urls.py
core/
models.py
admin.py
views/
init.py
reports.py
search.py
actions.py
templates/
base.html
reports/
stock_on_hand.html
cashflow.html
valuation.html
search/
products.html
orders.html
invoices.html
static/
js/charts.js
translations/
locale/vi/LC_MESSAGES/django.po
locale/en/LC_MESSAGES/django.po
---

## 3) DATABASE SCHEMA (18 BẢNG + TRƯỜNG)

> Khoá chính chuẩn: `TênBảngID` (INT IDENTITY / Auto). FK trùng tên PK bảng gốc. Tiền tệ: DECIMAL(18,2). Số lượng: DECIMAL(18,6). Ngày: DATETIME2.

1. **Units**
   - UnitID (PK), UnitName (varchar100), UnitSymbol (varchar50)

2. **ProductCategories**
   - CategoryID (PK), CategoryName (varchar255)

3. **Warehouses**
   - WarehouseID (PK), WarehouseCode (varchar50, UNIQUE), WarehouseName (varchar255), WarehouseAddress (varchar255)

4. **Partners**
   - PartnerID (PK), PartnerName (varchar255), PartnerPhone (varchar50), PartnerEmail (varchar255),
     TaxCode (varchar100), PartnerAddress (varchar255), PartnerType (varchar20), CreatedAt (datetime2 default)

5. **Employees**
   - EmployeeID (PK), FullName (varchar255), EmpPhone (varchar50), EmpEmail (varchar255), EmpRole (varchar100), CreatedAt (datetime2 default)

6. **Products**
   - ProductID (PK), SKU (varchar100 UNIQUE), ProductName (varchar255),
     CategoryID (FK), UnitID (FK),
     IsEquipment (bit), StandardCost (decimal18,2), SalePrice (decimal18,2),
     IsActive (bit default 1), CreatedAt (datetime2 default)

7. **PurchaseOrders**
   - POID (PK), SupplierID (FK Partners), OrderDate (date), POStatus (varchar20),
     ExpectedDate (date), CurrencyCode (varchar10 default 'VND'), Notes (text),
     CreatedBy (FK Employees), CreatedAt (datetime2 default)

8. **PurchaseOrderLines**
   - POLineID (PK), POID (FK CASCADE), ProductID (FK), Qty (decimal18,6), UnitPrice (decimal18,2), TaxRate (decimal9,6)

9. **SalesOrders**
   - SOID (PK), CustomerID (FK Partners), OrderDate (date), SOStatus (varchar20),
     CurrencyCode (varchar10), Notes (text), CreatedBy (FK Employees), CreatedAt (datetime2 default)

10. **SalesOrderLines**
    - SOLineID (PK), SOID (FK CASCADE), ProductID (FK), Qty (decimal18,6), UnitPrice (decimal18,2), TaxRate (decimal9,6)

11. **Invoices**
    - InvoiceID (PK), PartnerID (FK), InvoiceType (varchar30), InvoiceDate (date), DueDate (date),
      InvoiceStatus (varchar20), CurrencyCode (varchar10), TotalAmount (decimal18,2),
      RefNumber (varchar100), CreatedAt (datetime2 default)

12. **InvoiceLines**
    - InvoiceLineID (PK), InvoiceID (FK CASCADE), ProductID (FK NULL),
      LineDescription (text), Qty (decimal18,6 default 1), UnitPrice (decimal18,2 default 0), TaxRate (decimal9,6 default 0)

13. **CashAccounts**
    - AccountID (PK), AccountName (varchar100), AccountType (varchar10)

14. **Payments**
    - PaymentID (PK), AccountID (FK), PartnerID (FK NULL), InvoiceID (FK NULL),
      Direction (varchar5), Amount (decimal18,2), PaymentDate (date),
      PayMethod (varchar50), ReferenceNo (varchar100), CreatedAt (datetime2 default)

15. **ExpenseCategories**
    - ExpenseCategoryID (PK), ExpenseCategoryName (varchar255)

16. **Expenses**
    - ExpenseID (PK), ExpenseCategoryID (FK), PartnerID (FK NULL),
      ExpenseDate (date), Amount (decimal18,2), Description (text), PaymentID (FK NULL)

17. **StockMoves**
    - StockMoveID (PK), ProductID (FK), FromWarehouseID (FK NULL), ToWarehouseID (FK NULL),
      Qty (decimal18,6), UnitCost (decimal18,2), MoveDate (datetime2 default),
      RefType (varchar20), RefID (int NULL), Note (text)
    - Index: (ProductID, MoveDate), FromWarehouseID, ToWarehouseID

18. **Assets**
    - AssetID (PK), AssetName (varchar255), ProductID (FK NULL), SerialNo (varchar100),
      PurchaseDate (date NULL), PurchaseCost (decimal18,2 NULL), WarehouseID (FK NULL),
      AssetStatus (varchar20 default 'active'), Note (text)

### Views/Reports (SQL Server)
- `v_stock_on_hand(product_id, product_name, warehouse_id, warehouse_code, qty_on_hand)`
- `v_stock_valuation(product_id, product_name, inventory_value)`
- `v_cashflow_monthly(month_start, total_in, total_out, net)`

---

## 4) TÍNH NĂNG & TRANG MÀN HÌNH

### A) Đăng nhập & Phân quyền
- Roles: `admin`, `warehouse`, `accounting`, `sales`.
- Quy tắc:
  - `warehouse`: CRUD StockMoves, xem Products, Warehouses, báo cáo tồn.
  - `sales`: CRUD SalesOrders(+Lines), xem tồn, tạo Invoices customer, xem Payments (in).
  - `accounting`: CRUD Invoices/InvoiceLines, Payments, Expenses, Reports.
  - `admin`: full access, quản lý danh mục.
- Sử dụng Django Groups/Permissions. Trang “User & Roles” cho admin.

### B) Danh mục (CRUD)
- Units, ProductCategories, Products, Warehouses, Partners, Employees
- Ràng buộc:
  - Products.SKU unique
  - Warehouses.WarehouseCode unique
  - Products.UnitID/CategoryID bắt buộc
- Tìm kiếm theo tên, SKU, mã kho. Phân trang.

### C) Mua hàng
- PurchaseOrders (master-detail):
  - Tạo/sửa PO, inline POLines (sản phẩm, qty, giá).
  - Action “Đã nhận hàng” sinh **StockMoves nhập**: `from=null`, `to=warehouse`.
  - Có trạng thái: draft/confirmed/received/cancelled.
- Tìm kiếm theo nhà cung cấp, ngày, trạng thái, mã PO.

### D) Bán hàng
- SalesOrders (master-detail):
  - Tạo/sửa SO, inline SOLines.
  - Action “Xuất kho” sinh **StockMoves xuất**: `from=warehouse`, `to=null`.
  - Trạng thái: draft/confirmed/delivered/cancelled.
- Tìm kiếm theo khách hàng, ngày, trạng thái, mã SO.

### E) Hóa đơn & Thanh toán
- Invoices (+InvoiceLines):
  - Loại: `vendor_bill` hoặc `customer_invoice`.
  - Tính tổng `TotalAmount` từ Lines.
- Payments:
  - Direction: `in` hoặc `out`.
  - Liên kết InvoiceID nếu là thanh toán cho hóa đơn.
- Tra cứu theo đối tác, ngày, trạng thái, số tiền, tham chiếu.

### F) Chi phí
- Expenses (+Category, optional Partner, Payment).
- Tra cứu theo ngày, nhóm chi phí, đối tác.

### G) Kho
- StockMoves:
  - Nhập, xuất, chuyển kho, điều chỉnh.
  - Cho phép NULL ở From/To tuỳ hướng.
- Tìm kiếm theo product, warehouse, khoảng thời gian, ref.

### H) Báo cáo & Biểu đồ
- **Tồn kho theo kho** (dùng `v_stock_on_hand`). Filter: product, warehouse.
- **Giá trị tồn kho** (`v_stock_valuation`).
- **Dòng tiền theo tháng** (`v_cashflow_monthly`). Biểu đồ cột/đường bằng Chart.js.
- Export CSV/Excel cho mỗi báo cáo.

### I) Xoá/Khôi phục
- Dữ liệu lịch sử KHÔNG xoá cứng (trừ OrderLines/InvoiceLines khi xoá master).
- Dùng cờ `IsActive`/`Status=archived` với danh mục và giao dịch quan trọng.
- Trang “Thùng rác” (Recycle) cho admin xem & khôi phục.

### J) Tìm kiếm tổng hợp
- Trang “Search Center”:
  - Tab Products: theo tên, SKU, category, active.
  - Tab Orders: theo số, đối tác, ngày, trạng thái.
  - Tab Invoices/Payments: theo đối tác, ngày, số tiền, direction.
  - Tab StockMoves: theo product, warehouse, thời gian, ref.

### K) Đa ngôn ngữ
- Toàn bộ text qua `{% trans %}` và `gettext`.
- Switcher: `?lang=vi` hoặc `?lang=en`. Lưu session language.
- Cung cấp file mẫu `locale/vi` và `locale/en` với key phổ biến.

---

## 5) RÀNG BUỘC & QUY TẮC XỬ LÝ

- Không bật cascade delete cho quan hệ lịch sử (Products, Warehouses, Partners…).
- Cascade delete chỉ cho:
  - PurchaseOrders → PurchaseOrderLines
  - SalesOrders → SalesOrderLines
  - Invoices → InvoiceLines
- Giá vốn khi xuất: ban đầu dùng **đơn giá bình quân** (đơn giản). Công thức tính ở service (chưa cần FIFO).
- Validation:
  - `Qty > 0`, `UnitPrice ≥ 0`, `Amount > 0`.
  - Không cho xuất nếu tồn âm (tùy chọn: cảnh báo/khóa).
- Index:
  - Products.SKU (unique)
  - Warehouses.WarehouseCode (unique)
  - FK fields: Indexed (Duplicates OK)
  - StockMoves(ProductID, MoveDate)

---

## 6) MÔ HÌNH DỮ LIỆU DJANGO (GỢI Ý)

- Khai báo 18 model tương ứng (tên trường snake_case hoặc camelCase tùy convention).
- DecimalField cho tiền/qty (max_digits=18, decimal_places=2/6).
- DateField/DateTimeField cho ngày.
- BooleanField cho cờ.
- ForeignKey với `on_delete=PROTECT`, trừ 3 cặp Lines dùng `CASCADE`.

---

## 7) ENV & KẾT NỐI CSDL

`settings.py` ví dụ (SQL Server):
```python
DATABASES = {
  "default": {
    "ENGINE": "mssql",
    "NAME": "CompanyDB",
    "HOST": "QUOC_LOI",
    "OPTIONS": {
      "driver": "ODBC Driver 18 for SQL Server",
      "trustServerCertificate": True,
    },
  }
}
8) TODO ROADMAP (chi tiết, để Copilot/đội dev tick)
Foundation

 Tạo project Django + app core

 Cấu hình DB từ .env

 Tạo 18 models theo schema

 Tạo migrations, migrate

 Seed dữ liệu mẫu (Units, ProductCategories, Warehouses, CashAccounts)

Auth & RBAC

 Bật Django auth, tạo Groups: admin, warehouse, accounting, sales

 Gán permissions cho từng group

 Trang quản trị người dùng & gán role

Admin UI

 Đăng ký admin cho tất cả models

 Inlines: POLines trong PO, SOLines trong SO, InvoiceLines trong Invoices

 List filters/search_fields theo yêu cầu

 Admin actions: Export CSV, Mark received/delivered

Nghiệp vụ Kho

 View tạo StockMove nhập/xuất/chuyển

 Service tính tồn kho theo v_stock_on_hand

 Cảnh báo tồn âm khi xuất

Đơn mua/bán

 PO CRUD + action “Nhận hàng” sinh StockMoves nhập

 SO CRUD + action “Xuất kho” sinh StockMoves xuất

 Tính tổng giá trị đơn từ Lines

Hóa đơn & Thanh toán

 Invoices CRUD + Lines

 Payments CRUD (in/out), liên kết Invoice

 Kiểm tra công nợ (chênh lệch giữa tổng invoice và payments)

Chi phí

 Expenses CRUD + categories

 Liên kết payment nếu có

Báo cáo & Biểu đồ

 Tạo views SQL: v_stock_on_hand, v_stock_valuation, v_cashflow_monthly

 Trang báo cáo tồn kho + filter + export

 Trang cashflow theo tháng + Chart.js

 Trang valuation + export
Tìm kiếm & Xoá/Khôi phục
 Trang “Search Center” với tabs và filter
 Cờ is_active/status cho danh mục, trang “Recycle” cho admin
i18n
 Bọc text bằng {% trans %}/gettext
 Thêm language switcher (vi/en)
 Tạo django.po cho vi/en, compilemessages
API (tuỳ chọn)
 Cài DRF, tạo endpoints:
 /api/reports/stock-on-hand
 /api/reports/cashflow
 /api/products/search
 /api/orders/:type (po/so)
 JWT auth cho API
Deploy
 Settings prod (DEBUG=False, ALLOWED_HOSTS)

 Static files collect
 Gunicorn + Nginx (Linux) hoặc IIS (Windows)
 Backup job SQL Server (script)

9) TIÊU CHÍ HOÀN THÀNH (DOD)
CRUD đầy đủ cho 18 bảng, ràng buộc đúng.
3 báo cáo hoạt động và khớp số liệu.
Phân quyền theo nhóm hoạt động đúng.
i18n chuyển đổi vi/en đầy đủ trên các trang chính.
Export CSV/Excel cho báo cáo.
Test thủ công: tạo PO→nhập kho, SO→xuất kho, bill & payment in/out, xem báo cáo tồn/cashflow.

10) HƯỚNG DẪN DEV NGẮN
Tạo branch theo task, PR có mô tả + ảnh màn hình.
Viết test tối thiểu cho service tính tồn/cashflow.

Format code theo black + isort.
Nếu muốn Copilot “đọc luôn DB,” bạn có thể thêm file `db/schema.sql` chứa DDL (18 bảng + 3 view) theo schema trên để nó tham chiếu khi generate models/migrations.  
Muốn tôi đúc sẵn `schema.sql` đầy đủ cho SQL Server không? Tôi ném luôn bản đó để bạn dán vào repo cho gọn.

