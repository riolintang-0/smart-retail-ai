// Array untuk menyimpan data keranjang sementara
let cart = [];

const productSelect = document.getElementById('productSelect');
const quantityInput = document.getElementById('quantityInput');
const btnAdd = document.getElementById('btnAdd');
const cartBody = document.getElementById('cartBody');
const totalAmount = document.getElementById('totalAmount');
const hiddenCartData = document.getElementById('hiddenCartData');
const hiddenCustomer = document.getElementById('hiddenCustomer');
const customerSelect = document.getElementById('customerSelect');
const btnCheckout = document.getElementById('btnCheckout');

btnAdd.addEventListener('click', function() {
    if (productSelect.value === "") {
        alert("Silakan pilih barang terlebih dahulu!");
        return;
    }

    let selectedOption = productSelect.options[productSelect.selectedIndex];
    let productId = productSelect.value;
    let productName = selectedOption.getAttribute('data-name');
    let productPrice = parseFloat(selectedOption.getAttribute('data-price'));
    let qty = parseInt(quantityInput.value);

    let existingItem = cart.find(item => item.id === productId);
    if (existingItem) {
        existingItem.qty += qty;
    } else {
        cart.push({ id: productId, name: productName, price: productPrice, qty: qty });
    }

    updateCartUI();
    quantityInput.value = 1;
    productSelect.value = "";
});

function updateCartUI() {
    cartBody.innerHTML = '';
    let total = 0;

    cart.forEach((item, index) => {
        let subtotal = item.price * item.qty;
        total += subtotal;

        let tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${item.name}</td>
            <td>${item.qty}</td>
            <td>Rp ${subtotal}</td>
            <td><button type="button" class="btn btn-sm btn-danger" onclick="removeItem(${index})">X</button></td>
        `;
        cartBody.appendChild(tr);
    });

    totalAmount.innerText = 'Rp ' + total;
    hiddenCartData.value = JSON.stringify(cart);
    btnCheckout.disabled = cart.length === 0;
}

window.removeItem = function(index) {
    cart.splice(index, 1);
    updateCartUI();
};

customerSelect.addEventListener('change', function() {
    hiddenCustomer.value = this.value;
});