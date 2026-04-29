from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - Rp {self.price}"
    
class Customer(models.Model):
    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    segment = models.CharField(max_length=50, blank=True, null=True) # Segment AI (Tetap,Jarang , etc.)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

class Transaction(models.Model):
    # Jika Customer dihapus, transaksi tidak ikut terhapus (SET_NULL)
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Nota #{self.id} - {self.customer.name if self.customer else 'Guest'}"

class TransactionItem(models.Model):
    # Detail isi keranjang belanja
    transaction = models.ForeignKey(Transaction, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.RESTRICT)
    quantity = models.IntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2) # Harga saat dibeli (untuk jaga-jaga kalau harga barang naik besoknya)
    
    def __str__(self):
        return f"{self.quantity}x{self.product.name}"
