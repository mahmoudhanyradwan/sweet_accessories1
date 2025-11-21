from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.views.generic import ListView, DetailView, TemplateView
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from .models import Product, Order, Contact, Wallet

class HomeView(ListView):
    model = Product
    template_name = 'index.html'
    context_object_name = 'products'
    
    def get_queryset(self):
        return Product.objects.all().order_by('-created_at')[:12]
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['featured_products'] = Product.objects.all().order_by('-created_at')[:6]
        return context

class ProductDetailView(DetailView):
    model = Product
    template_name = 'product_detail.html'
    context_object_name = 'product'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['related_products'] = Product.objects.exclude(id=self.object.id).order_by('?')[:4]
        return context

class CheckoutView(CreateView):
    model = Order
    template_name = 'checkout.html'
    fields = ['customer_name', 'phone_number', 'address', 'wallet', 'transaction_id', 'transaction_image']
    success_url = reverse_lazy('success')
    
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['wallet'].queryset = Wallet.objects.filter(is_active=True)
        form.fields['wallet'].label = "اختاري نوع المحفظة"
        form.fields['customer_name'].label = "اسمك الكريم"
        form.fields['phone_number'].label = "رقم موبايلك"
        form.fields['address'].label = "عنوانك للتوصيل"
        form.fields['transaction_id'].label = "رقم العملية (Transaction ID)"
        form.fields['transaction_image'].label = "صورة التحويل (اختياري)"
        return form
    
    def form_valid(self, form):
        product_id = self.kwargs.get('product_id')
        product = get_object_or_404(Product, id=product_id)
        
        order = form.save(commit=False)
        order.save()
        order.products.add(product)
        
        messages.success(self.request, 'تم إرسال طلبك بنجاح! سنراجع الدفع وسنتصل بك قريبًا ❤️')
        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        product_id = self.kwargs.get('product_id')
        context['product'] = get_object_or_404(Product, id=product_id)
        return context

class ContactView(CreateView):
    model = Contact
    template_name = 'contact.html'
    fields = ['name', 'phone', 'message']
    success_url = reverse_lazy('contact_success')
    
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['name'].label = "اسمك"
        form.fields['phone'].label = "رقم هاتفك"
        form.fields['message'].label = "رسالتك لينا"
        return form
    
    def form_valid(self, form):
        messages.success(self.request, 'تم إرسال رسالتك بنجاح! سنتواصل معك في أقرب وقت ممكن.')
        return super().form_valid(form)

class SuccessView(TemplateView):
    template_name = 'success.html'

def get_wallet_number(request, wallet_id):
    try:
        wallet = Wallet.objects.get(id=wallet_id, is_active=True)
        return JsonResponse({
            'wallet_number': wallet.wallet_number,
            'wallet_name': wallet.get_name_display()
        })
    except Wallet.DoesNotExist:
        return JsonResponse({'error': 'المحفظة غير متاحة'}, status=404)