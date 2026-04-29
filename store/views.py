from django.shortcuts import render
from .models import Product, Transaction, Customer

# Create your views here.
def dashboard(request):
    # Mengambil total data dari database 
    total_products = Product.objects.count()
    total_customers = Customer.objects.count()
    total_transactions = Transaction.objects.count()
    
    # Membungkus data 
    context = {
        'products_count'     : total_products,
        'customers_count'    : total_customers,
        'transactions_count' : total_transactions,
    }
    
    # Mengirim data yang sudah di bungkus
    return render(request, 'store/dashboard.html', context)