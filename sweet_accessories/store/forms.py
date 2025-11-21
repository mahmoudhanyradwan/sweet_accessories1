from django import forms
from .models import Product, Order, Contact

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'image_url']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'أدخل اسم المنتج بالعربية'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'أدخل وصف مفصل عن المنتج'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'السعر بالجنيه المصري',
                'min': '0',
                'step': '0.01'
            }),
            'image_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://example.com/image.jpg'
            }),
        }
        labels = {
            'name': 'اسم المنتج',
            'description': 'وصف المنتج', 
            'price': 'السعر (جنيه)',
            'image_url': 'رابط الصورة',
        }
        help_texts = {
            'image_url': 'انسخ رابط الصورة من موقع imgbb بعد رفع الصورة هناك',
        }

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer_name', 'phone_number', 'address', 'wallet', 'transaction_id', 'transaction_image']
        widgets = {
            'customer_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'ادخل الاسم الكامل للعميل'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'مثال: 01012345678'
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'ادخل العنوان التفصيلي للتوصيل'
            }),
            'wallet': forms.Select(attrs={
                'class': 'form-control'
            }),
            'transaction_id': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'ادخل رقم العملية من المحفظة'
            }),
            'transaction_image': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'phone', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'اسم المرسل'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'رقم الهاتف للتواصل'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'اكتب رسالتك هنا...'
            }),
        }