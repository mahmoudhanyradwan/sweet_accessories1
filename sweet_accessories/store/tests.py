from django.test import TestCase
from django.urls import reverse
from .models import Product, Wallet

class StoreTests(TestCase):
    def setUp(self):
        self.wallet = Wallet.objects.create(
            name='vodafone_cash',
            wallet_number='01012345678',
            is_active=True
        )
        self.product = Product.objects.create(
            name='سوار أنيق',
            description='سوار جميل ومناسب لكل المناسبات',
            price=150.00,
            image_url='https://example.com/image.jpg'
        )
    
    def test_home_page_status_code(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
    
    def test_product_detail_page(self):
        response = self.client.get(reverse('product_detail', args=[self.product.id]))
        self.assertEqual(response.status_code, 200)
    
    def test_contact_page(self):
        response = self.client.get(reverse('contact'))
        self.assertEqual(response.status_code, 200)