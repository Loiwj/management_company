# Company Management System

Hệ thống quản lý nội bộ công ty được xây dựng bằng Django 4.2 với SQL Server. Hệ thống hỗ trợ quản lý toàn diện các hoạt động mua bán, kho bãi, tài chính và tài sản của công ty.

## 🚀 Tính năng chính

### 📊 Quản lý cơ bản
- **Khách hàng**: Quản lý thông tin khách hàng, hạn mức tín dụng
- **Nhà cung cấp**: Quản lý nhà cung cấp và điều kiện thanh toán
- **Sản phẩm**: Quản lý danh mục sản phẩm, giá vốn, giá bán
- **Kho**: Quản lý nhiều kho hàng

### 🛒 Mua bán
- **Đơn hàng bán**: Tạo và theo dõi đơn hàng bán hàng
- **Đơn hàng mua**: Quản lý đơn đặt hàng từ nhà cung cấp
- **Hóa đơn**: Xuất hóa đơn mua/bán
- **Thanh toán**: Theo dõi các khoản thu chi

### 📦 Quản lý kho
- **Nhập xuất kho**: Ghi nhận các giao dịch nhập/xuất/chuyển kho
- **Tồn kho**: Theo dõi tồn kho theo thời gian thực
- **Cảnh báo**: Thông báo khi sản phẩm sắp hết hàng

### 💰 Tài chính
- **Thu chi**: Quản lý các khoản thu chi
- **Chi phí**: Theo dõi các khoản chi phí hoạt động
- **Tài sản**: Quản lý tài sản cố định và khấu hao

### 📈 Báo cáo
- Báo cáo doanh thu theo thời gian
- Báo cáo tồn kho
- Báo cáo tài chính
- Xuất dữ liệu Excel/CSV

## 🛠 Công nghệ sử dụng

- **Backend**: Django 4.2, Django REST Framework
- **Database**: SQL Server Express (có thể dùng SQLite cho dev)
- **Frontend**: Bootstrap 5, Chart.js
- **Language**: Python 3.10+
- **Authentication**: Django Admin + Custom roles

## 📋 Yêu cầu hệ thống

- Python 3.10 trở lên
- SQL Server Express hoặc SQL Server
- 4GB RAM
- 2GB ổ cứng trống

## 🚀 Cài đặt

### 1. Clone project
```bash
git clone https://github.com/your-username/company-management.git
cd company-management
```

### 2. Tạo virtual environment
```bash
python -m venv venv
venv\\Scripts\\activate  # Windows
# source venv/bin/activate  # Linux/Mac
```

### 3. Cài đặt dependencies
```bash
pip install -r requirements.txt
```

### 4. Cấu hình database

#### Sử dụng SQL Server (Production):
Chỉnh sửa file `.env`:
```env
DB_ENGINE=mssql
DB_NAME=CompanyDB
DB_HOST=your-server-name
```

#### Sử dụng SQLite (Development):
```env
DB_ENGINE=sqlite
```

### 5. Migrate database
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Tạo superuser
```bash
python manage.py createsuperuser
```

### 7. Tạo dữ liệu mẫu (tùy chọn)
```bash
python manage.py create_sample_data
```

### 8. Chạy server
```bash
python manage.py runserver
```

Truy cập: http://127.0.0.1:8000/admin/

## 👥 Hệ thống phân quyền

### Admin
- Toàn quyền truy cập và quản lý hệ thống

### Sales (Kinh doanh)
- Quản lý khách hàng
- Tạo đơn hàng bán
- Xem báo cáo bán hàng

### Warehouse (Kho)
- Quản lý sản phẩm
- Nhập/xuất kho
- Xem báo cáo tồn kho

### Accounting (Kế toán)
- Quản lý hóa đơn
- Thu chi
- Báo cáo tài chính
- Quản lý tài sản

## 📊 Cấu trúc Database

### Bảng chính (18 bảng):
1. **Company** - Thông tin công ty
2. **Customer** - Khách hàng
3. **Supplier** - Nhà cung cấp
4. **ProductCategory** - Danh mục sản phẩm
5. **Product** - Sản phẩm
6. **Warehouse** - Kho
7. **SalesOrder** - Đơn hàng bán
8. **SalesOrderDetail** - Chi tiết đơn hàng bán
9. **PurchaseOrder** - Đơn hàng mua
10. **PurchaseOrderDetail** - Chi tiết đơn hàng mua
11. **Invoice** - Hóa đơn
12. **InvoiceDetail** - Chi tiết hóa đơn
13. **Payment** - Thanh toán
14. **InventoryTransaction** - Giao dịch kho
15. **Asset** - Tài sản
16. **ExpenseCategory** - Danh mục chi phí
17. **Expense** - Chi phí
18. **User** - Người dùng (Django built-in)

### Views (3 views):
1. **ProductInventoryView** - Tồn kho sản phẩm
2. **CustomerBalanceView** - Công nợ khách hàng
3. **SupplierBalanceView** - Công nợ nhà cung cấp

## 🔧 API Endpoints

### REST API
```
GET /api/customers/          - Danh sách khách hàng
GET /api/products/           - Danh sách sản phẩm
GET /api/sales-orders/       - Danh sách đơn hàng bán
GET /api/inventory/          - Tồn kho
POST /api/sales-orders/      - Tạo đơn hàng mới
```

### Export Data
```
GET /export/customers/       - Xuất danh sách khách hàng
GET /export/products/        - Xuất danh sách sản phẩm
GET /export/inventory/       - Xuất báo cáo tồn kho
```

## 📱 Responsive Design

Hệ thống được thiết kế responsive, hoạt động tốt trên:
- Desktop (1920x1080+)
- Tablet (768x1024)
- Mobile (375x667+)

## 🌐 Đa ngôn ngữ

Hỗ trợ:
- Tiếng Việt (mặc định)
- English

## 🔒 Bảo mật

- Authentication qua Django Admin
- Role-based access control
- CSRF protection
- SQL injection protection
- XSS protection

## 📈 Performance

- Database indexing
- Query optimization
- Lazy loading
- Pagination
- Caching (Redis ready)

## 🧪 Testing

```bash
# Chạy tests
python manage.py test

# Coverage report
coverage run manage.py test
coverage report
```

## 📝 Development Roadmap

### Phase 1: Foundation ✅
- [x] Models và Database setup
- [x] Django Admin interface
- [x] Basic CRUD operations
- [x] Sample data

### Phase 2: Enhanced UI (Trong tiến trình)
- [ ] Custom dashboard
- [ ] Advanced filtering
- [ ] Real-time notifications
- [ ] Mobile app

### Phase 3: Advanced Features
- [ ] Workflow automation
- [ ] Integration với third-party
- [ ] Advanced reporting
- [ ] Multi-company support

## 🤝 Contributing

1. Fork project
2. Tạo feature branch
3. Commit changes
4. Push lên branch
5. Tạo Pull Request

## 📄 License

MIT License - xem file LICENSE để biết thêm chi tiết.

## 📞 Support

- Email: duongquocloi1010@gmail.com
- GitHub Issues: [Create Issue](https://github.com/your-username/company-management/issues)

## 🎯 Quick Start Guide

### Cho người dùng mới:

1. **Đăng nhập admin**: http://127.0.0.1:8000/admin/
2. **Tạo danh mục sản phẩm** trước
3. **Thêm sản phẩm** với giá vốn, giá bán
4. **Tạo kho hàng**
5. **Thêm khách hàng và nhà cung cấp**
6. **Tạo đơn hàng đầu tiên**

### Workflow thông thường:

```
Khách hàng đặt hàng → Tạo Sales Order → Xuất kho → Tạo Invoice → Thu tiền
Cần nhập hàng → Tạo Purchase Order → Nhận hàng → Nhập kho → Thanh toán
```

## 📊 Dashboard Features

- Thống kê tổng quan (khách hàng, sản phẩm, đơn hàng, doanh thu)
- Biểu đồ doanh thu theo tháng
- Top sản phẩm bán chạy
- Cảnh báo sản phẩm sắp hết hàng
- Hoạt động gần đây

---

**Phát triển bởi**: Dương Quốc Lợi  
**Version**: 1.0  
**Ngày cập nhật**: 02/09/2025
