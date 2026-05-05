

(function(){
  const products = window.PRODUCTS || [];
  const BASE = window.STATIC_BASE || '';

  function formatPrice(value){
    return new Intl.NumberFormat('es-CL',{style:'currency',currency:'CLP',maximumFractionDigits:0}).format(value);
  }

  function productCard(product, imgPrefix){
    return `
      <div class="col-12 col-md-6 col-xl-3">
        <article class="perfume-card">
          <div class="image-wrap">
            <span class="badge-brand">${product.badge}</span>
            <img src="${imgPrefix}${product.id}.svg" alt="${product.name}" class="img-fluid rounded-4"/>
          </div>
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-start gap-2 mb-2">
              <div>
                <p class="small text-gold mb-1">${product.category}</p>
                <h5 class="mb-1">${product.name}</h5>
                <p class="muted small mb-0">${product.inspiration}</p>
              </div>
            </div>
            <p class="muted small mb-3">${product.desc}</p>
            <div class="d-flex flex-wrap gap-2 mb-3">
              <span class="tag">${product.brand}</span>
              <span class="tag">${product.family}</span>
            </div>
            <div class="d-flex align-items-center justify-content-between gap-2">
              <span class="price">${formatPrice(product.price)}</span>
              <div class="d-flex gap-2">
                <a class="btn btn-sm btn-outline-brand" href="${window.URL_PRODUCTO || '#'}?id=${product.id}">Ver más</a>
                <button class="btn btn-sm btn-brand add-to-cart" data-id="${product.id}">Añadir</button>
              </div>
            </div>
          </div>
        </article>
      </div>`;
  }

  function renderHome(){
    const featured = document.getElementById('featured-products');
    if(!featured) return;
    featured.innerHTML = products.slice(0,8).map(p => productCard(p, BASE)).join('');
  }

  function renderCatalog(){
    const target = document.getElementById('catalog-grid');
    if(!target) return;

    const params  = new URLSearchParams(location.search);
    const current = params.get('cat') || 'Todos';
    const filterBar = document.getElementById('catalog-filters');

    if(filterBar){
      filterBar.innerHTML = ['Todos','Mujer','Hombre','Nicho'].map(item => `
        <a href="?cat=${encodeURIComponent(item)}" class="btn ${item===current?'btn-brand':'btn-outline-brand'} btn-sm">${item}</a>
      `).join('');
    }

    const filtered = current === 'Todos' ? products : products.filter(p => p.category === current);
    target.innerHTML = filtered.map(p => productCard(p, BASE)).join('');
  }

  function renderProduct(){
    const wrap = document.getElementById('product-detail');
    if(!wrap) return;
    const id      = new URLSearchParams(location.search).get('id');
    const product = products.find(p => p.id === id) || products[0];
    document.title = `${product.name} | Fragancia Cautiva`;

    wrap.innerHTML = `
      <div class="row g-4 align-items-stretch">
        <div class="col-12 col-lg-6">
          <div class="visual h-100 p-4">
            <img src="${BASE}${product.id}.svg" alt="${product.name}" class="img-fluid rounded-4 shadow"/>
          </div>
        </div>
        <div class="col-12 col-lg-6">
          <div class="copy h-100 d-flex flex-column">
            <p class="text-gold text-uppercase small mb-2">${product.category} · ${product.brand}</p>
            <h1 class="section-title mb-2">${product.name}</h1>
            <p class="fs-5 text-gold mb-3">${product.inspiration}</p>
            <p class="muted mb-4">${product.desc}</p>
            <div class="meta-list mb-4">
              <div class="meta-item"><span class="small text-gold d-block mb-1">Formato</span>${product.sizes}</div>
              <div class="meta-item"><span class="small text-gold d-block mb-1">Familia olfativa</span>${product.family}</div>
              <div class="meta-item"><span class="small text-gold d-block mb-1">Colección</span>${product.badge}</div>
              <div class="meta-item"><span class="small text-gold d-block mb-1">Stock estimado</span>${25 + Math.floor(product.price/1000)} unidades</div>
            </div>
            <div class="d-flex flex-wrap align-items-center gap-3 mt-auto">
              <span class="price">${formatPrice(product.price)}</span>
              <button class="btn btn-brand add-to-cart" data-id="${product.id}">Añadir al carrito</button>
              <a class="btn btn-outline-brand" href="${window.URL_CATALOGO || '#'}">Volver al catálogo</a>
            </div>
          </div>
        </div>
      </div>
    `;

    const related = document.getElementById('related-products');
    if(related){
      related.innerHTML = products
        .filter(p => p.id !== product.id && p.category === product.category)
        .slice(0,4)
        .map(p => productCard(p, BASE))
        .join('');
    }
  }

  function updateCartBadge(){
    const cart = JSON.parse(localStorage.getItem('fc_cart') || '[]');
    document.querySelectorAll('[data-cart-count]').forEach(el =>
      el.textContent = cart.reduce((acc,item)=>acc+item.qty,0)
    );
  }

  function addToCart(id){
    const product = products.find(p => p.id === id);
    if(!product) return;
    const cart  = JSON.parse(localStorage.getItem('fc_cart') || '[]');
    const found = cart.find(item => item.id === id);
    if(found){ found.qty += 1; } else { cart.push({...product, qty:1}); }
    localStorage.setItem('fc_cart', JSON.stringify(cart));
    updateCartBadge();
    alert(`"${product.name}" fue añadido al carrito.`);
  }

  document.addEventListener('click', e => {
    const btn = e.target.closest('.add-to-cart');
    if(btn) addToCart(btn.dataset.id);
  });

  renderHome();
  renderCatalog();
  renderProduct();
  updateCartBadge();
})();
