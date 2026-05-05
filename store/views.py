import json
from django.db import transaction as db_transaction # keamanan database
from django.shortcuts import render, redirect
from .forms import ProductForm
from .models import Product, Transaction, Customer, TransactionItem
from django.contrib import messages # pop up notifikasi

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

# manajer melihat daftar produk
def product_list(request):
    # mengambil semua product dari database , order by id desc
    products = Product.objects.all().order_by('-id')
    return render(request, 'store/product_list.html', {'products': products})

# manajer untuk menambah produk baru
def product_create(request):
    if request.method == 'POST': # Jika user menekan tombol "Simpan"
        form = ProductForm(request.POST)
        if form.is_valid():      # otomatis mengecek apakah data aman
            form.save()          # Langsung simpan ke database PostgreSQL
            return redirect('product_list') # Tendang user kembali ke halaman daftar produk
    else:
        form = ProductForm()     # Jika user baru membuka halaman, berikan form kosong
        
    return render(request, 'store/product_form.html', {'form': form})

def pos_system(request):
    
    if request.method == 'POST':
        # -- DEBUG FLAG --
        print(" TOMBOL PROSES DITEKAN")

        # 1. Menangkap data mentah dari form HTML
        customer_id = request.POST.get('customer_id')
        cart_data_raw = request.POST.get('cart_data')
        
        print(f"Data Pelanggan: {customer_id}")
        print(f"Data Keranjang: {cart_data_raw}")
        # ---------------------
        
        # 2. Mengubah string JSON dari JavaScript menjadi List Python
        if cart_data_raw:
            cart = json.loads(cart_data_raw)
            # . . . (kode pengecekan cart kosong tetap di sini) . . .
            
            #jika keranjang kosong , tolak
            if not cart:
                messages.error(request, "Keranjang kosong!")
                return redirect('pos')
            
            # 3. Menggunakan Atomic Transaction (!!)
            # mencegah data rusak jika server mati di tengah proses
            try:
                with db_transaction.atomic():
                    #a. Tentukan siapa pelanggan
                    selected_customer = None
                    if customer_id:
                        selected_customer = Customer.objects.get(id=customer_id)
                    #b. Buat Nota Induk (Transaction) dulu
                    new_transaction = Transaction.objects.create(
                        customer=selected_customer,
                        total_amount= 0 # set awal
                    )
                    
                    grand_total = 0
                    
                    #c. Looping setiap barang di keranjang
                    for item in cart:
                        product = Product.objects.get(id=item['id'])
                        qty = int(item['qty'])
                        subtotal = product.price * qty
                    
                        # kurangi stok barang di etalase
                        product.stock -= qty
                        product.save()
                        
                        # Buat rincian isi keranjang (TransactionItem)
                        TransactionItem.objects.create(
                            transaction=new_transaction,
                            product=product,
                            quantity=qty,
                            price=product.price # harga saat dibeli
                        )
                        
                        grand_total += subtotal
                    
                    #d. Update total harga di Nota Induk
                    new_transaction.total_amount = grand_total
                    new_transaction.save()
                    
                    #e. Munculkan pesan sukses
                    messages.success(request, f"Transaksi Sukses! Total: Rp {grand_total}")
                    return redirect('pos') # Refresh halaman kasir untuk pelanggan berikutnya
                
            except ValueError as e:
                print ("ERROR VALUE:",e)
                # jika stok kurang, batalkan semua proses (rollback)
                messages.error(request, str(e))
                return redirect('pos')
            except Exception as e:
                print ("ERROR VALUE:",e)
                #jika ada error database lain
                messages.error(request, "Terjadi kesalahan sistem saat memproses transaksi.")
                return redirect('pos')
    
    # Jika method GET (hanya membuka halaman)
    product = Product.objects.filter(stock__gt=0).order_by('name')
    customer = Customer.objects.all().order_by('name')
    
    context = {
        'products': product,
        'customer': customer
    }
    return render(request, 'store/pos.html', context)


                
