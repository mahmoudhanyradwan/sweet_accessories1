from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="اسم المنتج")
    description = models.TextField(verbose_name="الوصف")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="السعر")
    image_url = models.URLField(max_length=500, verbose_name="رابط الصورة")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "منتج"
        verbose_name_plural = "المنتجات"
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name

class Wallet(models.Model):
    WALLET_TYPES = [
        ('vodafone_cash', 'فودافون كاش'),
        ('we_pay', 'وي باي'),
        ('instapay', 'انستا باي'),
    ]
    
    name = models.CharField(max_length=50, choices=WALLET_TYPES, verbose_name="نوع المحفظة")
    wallet_number = models.CharField(max_length=20, verbose_name="رقم المحفظة")
    is_active = models.BooleanField(default=True, verbose_name="نشط")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "محفظة"
        verbose_name_plural = "المحافظ"
        ordering = ['name']
    
    def __str__(self):
        return self.get_name_display()

class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'قيد المراجعة'),
        ('confirmed', 'تم التأكيد'),
        ('rejected', 'مرفوض'),
    ]
    
    customer_name = models.CharField(max_length=100, verbose_name="اسم العميل")
    phone_number = models.CharField(max_length=15, verbose_name="رقم الموبايل")
    address = models.TextField(verbose_name="العنوان")
    wallet = models.ForeignKey(Wallet, on_delete=models.CASCADE, verbose_name="نوع المحفظة")
    transaction_id = models.CharField(max_length=100, verbose_name="رقم العملية")
    transaction_image = models.ImageField(upload_to='transactions/', blank=True, null=True, verbose_name="صورة العملية")
    products = models.ManyToManyField(Product, verbose_name="المنتجات")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="الحالة")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "طلب"
        verbose_name_plural = "الطلبات"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"طلب {self.id} - {self.customer_name}"
    
    def total_price(self):
        return sum(product.price for product in self.products.all())

class Contact(models.Model):
    name = models.CharField(max_length=100, verbose_name="الاسم")
    phone = models.CharField(max_length=15, verbose_name="رقم الهاتف")
    message = models.TextField(verbose_name="الرسالة")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "رسالة تواصل"
        verbose_name_plural = "رسائل التواصل"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"رسالة من {self.name}"