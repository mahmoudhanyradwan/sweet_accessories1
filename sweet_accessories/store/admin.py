from django.contrib import admin
from django.utils.html import format_html
from .models import Product, Wallet, Order, Contact
from .forms import ProductForm, OrderForm


# ==========================
# Product Admin
# ==========================
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    form = ProductForm
    
    list_display = ['name', 'price', 'image_preview', 'created_at', 'updated_at']
    list_filter = ['created_at', 'price']
    search_fields = ['name', 'description']
    ordering = ['-created_at']
    list_per_page = 20

    readonly_fields = ['created_at', 'updated_at', 'image_preview_large']

    fieldsets = (
        ('المعلومات الأساسية', {
            'fields': ('name', 'description', 'price')
        }),
        ('صورة المنتج', {
            'fields': ('image_url', 'image_preview_large'),
            'description': 'أدخل رابط الصورة من موقع imgbb أو أي خدمة تخزين صور'
        }),
        ('معلومات إضافية', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )

    def image_preview(self, obj):
        if obj.image_url:
            return format_html(
                '<img src="{}" style="width: 50px; height: 50px; object-fit: cover; border-radius: 5px;" />',
                obj.image_url
            )
        return "لا توجد صورة"
    image_preview.short_description = 'صورة مصغرة'

    def image_preview_large(self, obj):
        if obj.image_url:
            return format_html(
                '<img src="{}" style="width: 200px; height: 200px; object-fit: cover; border-radius: 10px; border: 2px solid #ff69b4;" /><br><small>معاينة الصورة</small>',
                obj.image_url
            )
        return "لا توجد صورة"
    image_preview_large.short_description = 'معاينة الصورة'


# ==========================
# Wallet Admin
# ==========================
@admin.register(Wallet)
class WalletAdmin(admin.ModelAdmin):
    list_display = ['get_name_display', 'wallet_number', 'is_active', 'created_at']
    list_filter = ['name', 'is_active', 'created_at']
    search_fields = ['wallet_number']
    list_per_page = 10

    list_editable = ['is_active', 'wallet_number']
    readonly_fields = ['created_at']

    fieldsets = (
        ('معلومات المحفظة', {
            'fields': ('name', 'wallet_number', 'is_active')
        }),
        ('معلومات إضافية', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        })
    )


# ==========================
# Order Admin
# ==========================
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    form = OrderForm

    list_display = ['id', 'customer_name', 'phone_number', 'get_wallet_display', 'status', 'created_at', 'total_price_display']
    list_filter = ['status', 'wallet__name', 'created_at']
    search_fields = ['customer_name', 'phone_number', 'transaction_id']
    list_per_page = 20

    readonly_fields = ['created_at', 'updated_at', 'order_summary']
    list_editable = ['status']
    filter_horizontal = ['products']

    fieldsets = (
        ('معلومات العميل', {
            'fields': ('customer_name', 'phone_number', 'address')
        }),
        ('معلومات الدفع', {
            'fields': ('wallet', 'transaction_id', 'transaction_image')
        }),
        ('المنتجات', {
            'fields': ('products',)
        }),
        ('حالة الطلب',
        {
            'fields': ('status',)
        }),
        ('ملخص الطلب', {
            'fields': ('order_summary',),
            'classes': ('collapse',)
        }),
        ('التواريخ', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )

    def get_wallet_display(self, obj):
        return obj.wallet.get_name_display()
    get_wallet_display.short_description = 'نوع المحفظة'

    def total_price_display(self, obj):
        return f"{obj.total_price()} جنيه"
    total_price_display.short_description = 'المبلغ الإجمالي'

    def order_summary(self, obj):
        products_list = "".join(
            [f"<li>{product.name} - {product.price} جنيه</li>" for product in obj.products.all()]
        )
        return format_html(
            f"""
            <div style="background: #f8f9fa; padding: 15px; border-radius: 10px; border-right: 4px solid #ff69b4;">
                <h4>ملخص الطلب #{obj.id}</h4>
                <p><strong>العميل:</strong> {obj.customer_name}</p>
                <p><strong>الهاتف:</strong> {obj.phone_number}</p>
                <p><strong>المحفظة:</strong> {obj.wallet.get_name_display()}</p>
                <p><strong>رقم العملية:</strong> {obj.transaction_id}</p>
                <p><strong>المنتجات:</strong></p>
                <ul>{products_list}</ul>
                <p><strong>الإجمالي:</strong> {obj.total_price()} جنيه</p>
            </div>
            """
        )
    order_summary.short_description = 'ملخص الطلب'


# ==========================
# Contact Admin
# ==========================
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'message_preview', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'phone', 'message']
    list_per_page = 20

    readonly_fields = ['name', 'phone', 'message', 'created_at', 'contact_details']

    fieldsets = (
        ('معلومات المرسل', {
            'fields': ('name', 'phone')
        }),
        ('الرسالة', {
            'fields': ('message',)
        }),
        ('تفاصيل الرسالة', {
            'fields': ('contact_details',),
            'classes': ('collapse',)
        }),
        ('معلومات إضافية', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        })
    )

    def message_preview(self, obj):
        return obj.message[:50] + "..." if len(obj.message) > 50 else obj.message
    message_preview.short_description = 'معاينة الرسالة'

    def contact_details(self, obj):
        return format_html(
            f"""
            <div style="background: #f8f9fa; padding: 15px; border-radius: 10px; border-right: 4px solid #ff69b4;">
                <h4>تفاصيل الرسالة #{obj.id}</h4>
                <p><strong>الاسم:</strong> {obj.name}</p>
                <p><strong>الهاتف:</strong> {obj.phone}</p>
                <p><strong>وقت الإرسال:</strong> {obj.created_at.strftime('%Y-%m-%d %H:%M')}</p>
                <p><strong>الرسالة الكاملة:</strong></p>
                <div style="background: white; padding: 10px; border-radius: 5px; border: 1px solid #ddd;">
                    {obj.message}
                </div>
            </div>
            """
        )
    contact_details.short_description = 'تفاصيل الرسالة'