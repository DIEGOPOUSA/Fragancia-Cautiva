
(function(){
  function getCart(){ return JSON.parse(localStorage.getItem('fc_cart') || '[]'); }
  function setCart(cart){ localStorage.setItem('fc_cart', JSON.stringify(cart)); }

  function formatPrice(value){
    return new Intl.NumberFormat('es-CL',{style:'currency',currency:'CLP',maximumFractionDigits:0}).format(value);
  }

  function renderCart(){
    const wrap = document.getElementById('cart-items');
    const subtotalEl = document.getElementById('cart-subtotal');
    const totalEl = document.getElementById('cart-total');
    const emptyEl = document.getElementById('cart-empty');

    if(!wrap) return;
    const cart = getCart();
    if(cart.length === 0){
      wrap.innerHTML = '';
      emptyEl.classList.remove('d-none');
      subtotalEl.textContent = formatPrice(0);
      totalEl.textContent = formatPrice(0);
      return;
    }

    emptyEl.classList.add('d-none');
    wrap.innerHTML = cart.map(item => `
      <div class="cart-item mb-3">
        <img src="../assets/images/products/${item.id}.svg" alt="${item.name}">
        <div>
          <h5 class="mb-1">${item.name}</h5>
          <p class="muted small mb-2">${item.inspiration}</p>
          <div class="d-flex flex-wrap gap-2 align-items-center">
            <button class="btn btn-sm btn-outline-brand qty-down" data-id="${item.id}">-</button>
            <span>${item.qty}</span>
            <button class="btn btn-sm btn-outline-brand qty-up" data-id="${item.id}">+</button>
            <button class="btn btn-sm btn-outline-danger remove-item" data-id="${item.id}">Eliminar</button>
          </div>
        </div>
        <div class="text-end">
          <div class="price mb-2">${formatPrice(item.price * item.qty)}</div>
          <small class="muted">${formatPrice(item.price)} c/u</small>
        </div>
      </div>
    `).join('');

    const subtotal = cart.reduce((acc,item)=>acc + item.price * item.qty, 0);
    const shipping = subtotal > 50000 ? 0 : 3990;
    subtotalEl.textContent = formatPrice(subtotal);
    totalEl.textContent = formatPrice(subtotal + shipping);
  }

  document.addEventListener('click', e => {
    const cart = getCart();
    if(e.target.closest('.qty-up')){
      const id = e.target.closest('.qty-up').dataset.id;
      const item = cart.find(i => i.id === id);
      if(item) item.qty += 1;
      setCart(cart); renderCart();
    }
    if(e.target.closest('.qty-down')){
      const id = e.target.closest('.qty-down').dataset.id;
      const item = cart.find(i => i.id === id);
      if(item && item.qty > 1) item.qty -= 1;
      setCart(cart); renderCart();
    }
    if(e.target.closest('.remove-item')){
      const id = e.target.closest('.remove-item').dataset.id;
      setCart(cart.filter(i => i.id !== id)); renderCart();
    }
    if(e.target.closest('#clear-cart')){
      setCart([]); renderCart();
    }
  });

  document.addEventListener('DOMContentLoaded', renderCart);
})();
