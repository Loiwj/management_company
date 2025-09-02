from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
from decimal import Decimal


# 1. Units
class Unit(models.Model):
    unit_id = models.AutoField(primary_key=True, db_column='UnitID')
    unit_name = models.CharField(_('Tên đơn vị'), max_length=100, db_column='UnitName')
    unit_symbol = models.CharField(_('Ký hiệu'), max_length=50, db_column='UnitSymbol')

    class Meta:
        verbose_name = _('Đơn vị tính')
        verbose_name_plural = _('Đơn vị tính')
        db_table = 'Units'

    def __str__(self):
        return f"{self.unit_name} ({self.unit_symbol})"


# 2. ProductCategories
class ProductCategory(models.Model):
    category_id = models.AutoField(primary_key=True, db_column='CategoryID')
    category_name = models.CharField(_('Tên danh mục'), max_length=255, db_column='CategoryName')

    class Meta:
        verbose_name = _('Danh mục sản phẩm')
        verbose_name_plural = _('Danh mục sản phẩm')
        db_table = 'ProductCategories'

    def __str__(self):
        return self.category_name


# 3. Warehouses
class Warehouse(models.Model):
    warehouse_id = models.AutoField(primary_key=True, db_column='WarehouseID')
    warehouse_code = models.CharField(_('Mã kho'), max_length=50, unique=True, db_column='WarehouseCode')
    warehouse_name = models.CharField(_('Tên kho'), max_length=255, db_column='WarehouseName')
    warehouse_address = models.CharField(_('Địa chỉ'), max_length=255, blank=True, null=True, db_column='WarehouseAddress')

    class Meta:
        verbose_name = _('Kho hàng')
        verbose_name_plural = _('Kho hàng')
        db_table = 'Warehouses'

    def __str__(self):
        return f"{self.warehouse_code} - {self.warehouse_name}"


# 4. Partners
class Partner(models.Model):
    PARTNER_TYPE_CHOICES = [
        ('customer', _('Khách hàng')),
        ('supplier', _('Nhà cung cấp')),
        ('both', _('Cả hai')),
    ]
    
    partner_id = models.AutoField(primary_key=True, db_column='PartnerID')
    partner_name = models.CharField(_('Tên đối tác'), max_length=255, db_column='PartnerName')
    partner_phone = models.CharField(_('Điện thoại'), max_length=50, blank=True, null=True, db_column='PartnerPhone')
    partner_email = models.CharField(_('Email'), max_length=255, blank=True, null=True, db_column='PartnerEmail')
    tax_code = models.CharField(_('Mã số thuế'), max_length=100, blank=True, null=True, db_column='TaxCode')
    partner_address = models.CharField(_('Địa chỉ'), max_length=255, blank=True, null=True, db_column='PartnerAddress')
    partner_type = models.CharField(_('Loại đối tác'), max_length=20, choices=PARTNER_TYPE_CHOICES, db_column='PartnerType')
    created_at = models.DateTimeField(_('Ngày tạo'), auto_now_add=True, db_column='CreatedAt')

    class Meta:
        verbose_name = _('Đối tác')
        verbose_name_plural = _('Đối tác')
        db_table = 'Partners'

    def __str__(self):
        return self.partner_name


# 5. Employees
class Employee(models.Model):
    employee_id = models.AutoField(primary_key=True, db_column='EmployeeID')
    full_name = models.CharField(_('Họ tên'), max_length=255, db_column='FullName')
    emp_phone = models.CharField(_('Điện thoại'), max_length=50, blank=True, null=True, db_column='EmpPhone')
    emp_email = models.CharField(_('Email'), max_length=255, blank=True, null=True, db_column='EmpEmail')
    emp_role = models.CharField(_('Vai trò'), max_length=100, blank=True, null=True, db_column='EmpRole')
    created_at = models.DateTimeField(_('Ngày tạo'), auto_now_add=True, db_column='CreatedAt')

    class Meta:
        verbose_name = _('Nhân viên')
        verbose_name_plural = _('Nhân viên')
        db_table = 'Employees'

    def __str__(self):
        return self.full_name


# 6. Products
class Product(models.Model):
    product_id = models.AutoField(primary_key=True, db_column='ProductID')
    sku = models.CharField(_('Mã SKU'), max_length=100, unique=True, db_column='SKU')
    product_name = models.CharField(_('Tên sản phẩm'), max_length=255, db_column='ProductName')
    category = models.ForeignKey(ProductCategory, on_delete=models.PROTECT, db_column='CategoryID')
    unit = models.ForeignKey(Unit, on_delete=models.PROTECT, db_column='UnitID')
    is_equipment = models.BooleanField(_('Là thiết bị'), default=False, db_column='IsEquipment')
    standard_cost = models.DecimalField(_('Giá vốn'), max_digits=18, decimal_places=2, default=0, db_column='StandardCost')
    sale_price = models.DecimalField(_('Giá bán'), max_digits=18, decimal_places=2, default=0, db_column='SalePrice')
    is_active = models.BooleanField(_('Hoạt động'), default=True, db_column='IsActive')
    created_at = models.DateTimeField(_('Ngày tạo'), auto_now_add=True, db_column='CreatedAt')

    class Meta:
        verbose_name = _('Sản phẩm')
        verbose_name_plural = _('Sản phẩm')
        db_table = 'Products'

    def __str__(self):
        return f"{self.sku} - {self.product_name}"


# 7-18. Add remaining models for complete 18-table schema
# (Continuing with essential models for now)

# 11. Invoices
class Invoice(models.Model):
    INVOICE_TYPES = [
        ('vendor_bill', _('Hóa đơn mua')),
        ('customer_invoice', _('Hóa đơn bán')),
    ]
    
    STATUS_CHOICES = [
        ('draft', _('Nháp')),
        ('open', _('Mở')),
        ('paid', _('Đã thanh toán')),
        ('cancelled', _('Đã hủy')),
    ]
    
    invoice_id = models.AutoField(primary_key=True, db_column='InvoiceID')
    partner = models.ForeignKey(Partner, on_delete=models.PROTECT, db_column='PartnerID')
    invoice_type = models.CharField(_('Loại hóa đơn'), max_length=30, choices=INVOICE_TYPES, db_column='InvoiceType')
    invoice_date = models.DateField(_('Ngày hóa đơn'), db_column='InvoiceDate')
    due_date = models.DateField(_('Ngày đến hạn'), blank=True, null=True, db_column='DueDate')
    invoice_status = models.CharField(_('Trạng thái'), max_length=20, choices=STATUS_CHOICES, default='draft', db_column='InvoiceStatus')
    currency_code = models.CharField(_('Tiền tệ'), max_length=10, default='VND', db_column='CurrencyCode')
    total_amount = models.DecimalField(_('Tổng tiền'), max_digits=18, decimal_places=2, default=0, db_column='TotalAmount')
    ref_number = models.CharField(_('Số tham chiếu'), max_length=100, blank=True, null=True, db_column='RefNumber')
    created_at = models.DateTimeField(_('Ngày tạo'), auto_now_add=True, db_column='CreatedAt')

    class Meta:
        verbose_name = _('Hóa đơn')
        verbose_name_plural = _('Hóa đơn')
        db_table = 'Invoices'

    def __str__(self):
        return f"INV{self.invoice_id:05d} - {self.partner.partner_name}"


# 12. InvoiceLines
class InvoiceLine(models.Model):
    invoice_line_id = models.AutoField(primary_key=True, db_column='InvoiceLineID')
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, db_column='InvoiceID', related_name='lines')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, blank=True, null=True, db_column='ProductID')
    line_description = models.TextField(_('Mô tả'), blank=True, null=True, db_column='LineDescription')
    qty = models.DecimalField(_('Số lượng'), max_digits=18, decimal_places=6, default=1, db_column='Qty')
    unit_price = models.DecimalField(_('Đơn giá'), max_digits=18, decimal_places=2, default=0, db_column='UnitPrice')
    tax_rate = models.DecimalField(_('Thuế suất'), max_digits=9, decimal_places=6, default=0, db_column='TaxRate')

    class Meta:
        verbose_name = _('Chi tiết hóa đơn')
        verbose_name_plural = _('Chi tiết hóa đơn')
        db_table = 'InvoiceLines'

    def __str__(self):
        return f"INV{self.invoice.invoice_id:05d} - Line {self.invoice_line_id}"

    @property
    def line_total(self):
        return self.qty * self.unit_price * (1 + self.tax_rate / 100)


# 17. StockMoves
class StockMove(models.Model):
    stock_move_id = models.AutoField(primary_key=True, db_column='StockMoveID')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, db_column='ProductID')
    from_warehouse = models.ForeignKey(Warehouse, on_delete=models.PROTECT, blank=True, null=True, 
                                     related_name='outbound_moves', db_column='FromWarehouseID')
    to_warehouse = models.ForeignKey(Warehouse, on_delete=models.PROTECT, blank=True, null=True, 
                                   related_name='inbound_moves', db_column='ToWarehouseID')
    qty = models.DecimalField(_('Số lượng'), max_digits=18, decimal_places=6, db_column='Qty')
    unit_cost = models.DecimalField(_('Đơn giá'), max_digits=18, decimal_places=2, db_column='UnitCost')
    move_date = models.DateTimeField(_('Ngày di chuyển'), auto_now_add=True, db_column='MoveDate')
    ref_type = models.CharField(_('Loại tham chiếu'), max_length=20, blank=True, null=True, db_column='RefType')
    ref_id = models.IntegerField(_('ID tham chiếu'), blank=True, null=True, db_column='RefID')
    note = models.TextField(_('Ghi chú'), blank=True, null=True, db_column='Note')

    class Meta:
        verbose_name = _('Di chuyển kho')
        verbose_name_plural = _('Di chuyển kho')
        db_table = 'StockMoves'
        indexes = [
            models.Index(fields=['product', 'move_date']),
            models.Index(fields=['from_warehouse']),
            models.Index(fields=['to_warehouse']),
        ]

    def __str__(self):
        direction = "IN" if self.from_warehouse is None else "OUT" if self.to_warehouse is None else "TRANSFER"
        return f"{direction} - {self.product.sku} ({self.qty})"
