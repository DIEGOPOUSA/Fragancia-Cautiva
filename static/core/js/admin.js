
(function(){
  const products = window.PRODUCTS || [];
  function formatPrice(value){
    return new Intl.NumberFormat('es-CL',{style:'currency',currency:'CLP',maximumFractionDigits:0}).format(value);
  }

  const dashboard = document.getElementById('dashboard-metrics');
  if(dashboard){
    const metrics = [
      {title:'Ventas del mes', value:formatPrice(784320), helper:'Meta mensual 82%'},
      {title:'Pedidos procesados', value:'128', helper:'16 pendientes'},
      {title:'Clientes registrados', value:'542', helper:'32 nuevos esta semana'},
      {title:'Productos activos', value:String(products.length), helper:'3 sin stock crítico'}
    ];
    dashboard.innerHTML = metrics.map(item => `
      <div class="col-12 col-md-6 col-xl-3">
        <div class="dashboard-card p-4 h-100">
          <p class="muted mb-1">${item.title}</p>
          <div class="section-title mb-1" style="font-size:2.2rem">${item.value}</div>
          <small class="text-gold">${item.helper}</small>
        </div>
      </div>
    `).join('');
  }

  const productTable = document.getElementById('admin-product-table');
  if(productTable){
    productTable.innerHTML = products.map((p,idx)=>`
      <tr>
        <td>${idx+1}</td>
        <td>${p.name}</td>
        <td>${p.category}</td>
        <td>${p.sizes}</td>
        <td>${formatPrice(p.price)}</td>
        <td><span class="badge text-bg-dark">${20 + idx * 3}</span></td>
        <td>
          <button class="btn btn-sm btn-outline-brand">Editar</button>
          <button class="btn btn-sm btn-outline-danger">Eliminar</button>
        </td>
      </tr>
    `).join('');
  }

  const inventoryTable = document.getElementById('inventory-table');
  if(inventoryTable){
    inventoryTable.innerHTML = products.map((p,idx)=>`
      <tr>
        <td>${p.name}</td>
        <td>${p.brand}</td>
        <td>${12 + idx}</td>
        <td>${(12 + idx) < 16 ? '<span class="text-warning">Reposición sugerida</span>' : '<span class="text-success">Normal</span>'}</td>
        <td>${(idx % 2 === 0) ? 'Bodega central' : 'Tienda showroom'}</td>
      </tr>
    `).join('');
  }

  const orderTable = document.getElementById('orders-table');
  if(orderTable){
    const orders = [
      ['FC-1001','Camila Soto','Parfums Q01, Andrew’s F01','Pagado'],
      ['FC-1002','Matías Rojas','Parfums H20','Preparación'],
      ['FC-1003','Valentina Pérez','Andrew’s F25, Andrew’s F52','Despachado'],
      ['FC-1004','Benjamín Silva','Parfums Q52','Pendiente']
    ];
    orderTable.innerHTML = orders.map(row=>`
      <tr>
        <td>${row[0]}</td><td>${row[1]}</td><td>${row[2]}</td><td>${row[3]}</td>
      </tr>
    `).join('');
  }

  const usersTable = document.getElementById('users-table');
  if(usersTable){
    const users = [
      ['Camila Soto','camila@fraganciacautiva.cl','Cliente','Activo'],
      ['Matías Rojas','matias@fraganciacautiva.cl','Cliente','Activo'],
      ['Admin Principal','admin@fraganciacautiva.cl','Administrador','Activo'],
      ['Valentina Pérez','valentina@fraganciacautiva.cl','Cliente','Bloqueado']
    ];
    usersTable.innerHTML = users.map(row=>`
      <tr>
        <td>${row[0]}</td><td>${row[1]}</td><td>${row[2]}</td><td>${row[3]}</td>
      </tr>
    `).join('');
  }
})();
