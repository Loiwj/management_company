from django.contrib import admin
from django.contrib.auth.models import User, Group
from django.utils.translation import gettext_lazy as _
from .models import *


# Unregister default User and Group admin  
admin.site.unregister(User)
admin.site.unregister(Group)


# Custom User Admin with Groups
@admin.register(User)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active', 'get_groups')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'groups')
    search_fields = ('username', 'first_name', 'last_name', 'email')
    ordering = ('username',)
    filter_horizontal = ('groups', 'user_permissions')

    def get_groups(self, obj):
        return ', '.join([g.name for g in obj.groups.all()]) or '-'
    get_groups.short_description = _('Nhóm quyền')


# Re-register Group with custom admin
@admin.register(Group)
class CustomGroupAdmin(admin.ModelAdmin):
    list_display = ('name', 'get_permissions_count')
    search_fields = ('name',)
    filter_horizontal = ('permissions',)

    def get_permissions_count(self, obj):
        return obj.permissions.count()
    get_permissions_count.short_description = _('Số quyền')


# Core Models Admin
@admin.register(Unit)
class UnitAdmin(admin.ModelAdmin):
    list_display = ('unit_id', 'unit_name', 'unit_symbol', 'get_products_count')
    search_fields = ('unit_name', 'unit_symbol')
    ordering = ('unit_name',)
    list_editable = ('unit_name', 'unit_symbol')  # Enable inline editing
    list_per_page = 20
    
    # Add detailed form fields
    fieldsets = (
        (_('Thông tin đơn vị tính'), {
            'fields': ('unit_name', 'unit_symbol'),
            'classes': ('wide',),
        }),
    )
    
    def get_products_count(self, obj):
        from .models import Product
        count = Product.objects.filter(unit=obj).count()
        return f"{count} sản phẩm"
    get_products_count.short_description = _('Số sản phẩm sử dụng')
    get_products_count.admin_order_field = 'unit_name'


@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ('category_id', 'category_name')
    search_fields = ('category_name',)
    ordering = ('category_name',)


@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = ('warehouse_id', 'warehouse_code', 'warehouse_name', 'warehouse_address')
    search_fields = ('warehouse_code', 'warehouse_name')
    list_filter = ('warehouse_code',)
    ordering = ('warehouse_code',)


@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ('partner_id', 'partner_name', 'partner_type', 'partner_phone', 'partner_email', 'tax_code', 'created_at')
    list_filter = ('partner_type', 'created_at')
    search_fields = ('partner_name', 'partner_phone', 'partner_email', 'tax_code')
    ordering = ('partner_name',)
    readonly_fields = ('partner_id', 'created_at')
    list_per_page = 25
    actions = ['export_partners_csv']
    
    # Group related fields for better UX
    fieldsets = (
        (_('Thông tin cơ bản'), {
            'fields': ('partner_name', 'partner_type'),
            'classes': ('wide',),
        }),
        (_('Thông tin liên hệ'), {
            'fields': ('partner_phone', 'partner_email', 'partner_address'),
            'classes': ('wide',),
        }),
        (_('Thông tin thuế'), {
            'fields': ('tax_code',),
            'classes': ('wide',),
        }),
        (_('Thông tin hệ thống'), {
            'fields': ('partner_id', 'created_at'),
            'classes': ('collapse',),
        }),
    )
    
    def export_partners_csv(self, request, queryset):
        import csv
        from django.http import HttpResponse
        
        response = HttpResponse(content_type='text/csv; charset=utf-8')
        response['Content-Disposition'] = 'attachment; filename="partners.csv"'
        response.write('\ufeff')  # BOM for Excel UTF-8
        
        writer = csv.writer(response)
        writer.writerow(['ID', 'Tên đối tác', 'Loại', 'Điện thoại', 'Email', 'Địa chỉ', 'MST', 'Ngày tạo'])
        
        for partner in queryset:
            writer.writerow([
                partner.partner_id,
                partner.partner_name,
                partner.get_partner_type_display(),
                partner.partner_phone or '',
                partner.partner_email or '',
                partner.partner_address or '',
                partner.tax_code or '',
                partner.created_at.strftime('%Y-%m-%d %H:%M')
            ])
        
        self.message_user(request, f'Đã xuất {queryset.count()} đối tác ra file CSV.')
        return response
    
    export_partners_csv.short_description = _('Xuất CSV các đối tác đã chọn')


@admin.register(Employee)  
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('employee_id', 'full_name', 'emp_role', 'emp_phone', 'emp_email', 'created_at')
    search_fields = ('full_name', 'emp_phone', 'emp_email', 'emp_role')
    list_filter = ('emp_role', 'created_at')
    ordering = ('full_name',)
    readonly_fields = ('created_at',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_id', 'sku', 'product_name', 'category', 'unit', 'standard_cost', 'sale_price', 'is_active')
    list_filter = ('category', 'unit', 'is_active', 'is_equipment')
    search_fields = ('sku', 'product_name')
    ordering = ('sku',)
    readonly_fields = ('created_at',)
    
    # Group related fields
    fieldsets = (
        (_('Thông tin cơ bản'), {
            'fields': ('sku', 'product_name', 'category', 'unit', 'is_equipment')
        }),
        (_('Giá cả'), {
            'fields': ('standard_cost', 'sale_price')
        }),
        (_('Trạng thái'), {
            'fields': ('is_active', 'created_at')
        }),
    )


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('invoice_id', 'get_invoice_number', 'partner', 'invoice_type', 'invoice_date', 'total_amount', 'invoice_status')
    list_filter = ('invoice_type', 'invoice_status', 'invoice_date')
    search_fields = ('partner__partner_name', 'ref_number')
    ordering = ('-invoice_date', '-invoice_id')
    readonly_fields = ('created_at',)
    date_hierarchy = 'invoice_date'

    def get_invoice_number(self, obj):
        return f"INV{obj.invoice_id:05d}"
    get_invoice_number.short_description = _('Số hóa đơn')


class InvoiceLineInline(admin.TabularInline):
    model = InvoiceLine
    extra = 1
    fields = ('product', 'line_description', 'qty', 'unit_price', 'tax_rate', 'get_line_total')
    readonly_fields = ('get_line_total',)

    def get_line_total(self, obj):
        if obj.qty and obj.unit_price:
            return obj.line_total
        return 0
    get_line_total.short_description = _('Thành tiền')


# Add inlines to Invoice
InvoiceAdmin.inlines = [InvoiceLineInline]


@admin.register(InvoiceLine)
class InvoiceLineAdmin(admin.ModelAdmin):
    list_display = ('invoice_line_id', 'invoice', 'product', 'qty', 'unit_price', 'get_line_total')
    list_filter = ('invoice__invoice_type',)
    search_fields = ('invoice__partner__partner_name', 'product__product_name', 'line_description')
    
    def get_line_total(self, obj):
        return obj.line_total
    get_line_total.short_description = _('Thành tiền')


@admin.register(StockMove)
class StockMoveAdmin(admin.ModelAdmin):
    list_display = ('stock_move_id', 'product', 'get_direction', 'from_warehouse', 'to_warehouse', 'qty', 'unit_cost', 'move_date')
    list_filter = ('move_date', 'from_warehouse', 'to_warehouse', 'ref_type')
    search_fields = ('product__sku', 'product__product_name', 'note')
    ordering = ('-move_date',)
    date_hierarchy = 'move_date'
    readonly_fields = ('move_date',)

    def get_direction(self, obj):
        if obj.from_warehouse is None:
            return "IN"
        elif obj.to_warehouse is None:
            return "OUT"  
        else:
            return "TRANSFER"
    get_direction.short_description = _('Hướng')


# Customize admin site header and title
admin.site.site_header = _('Quản lý Công ty')
admin.site.site_title = _('Admin Công ty')
admin.site.index_title = _('Bảng điều khiển Quản lý')
