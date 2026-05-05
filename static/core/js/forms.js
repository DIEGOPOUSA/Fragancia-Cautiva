(function () {
  function setValidationState(input, isValid, message) {
    input.classList.toggle('is-valid', isValid);
    input.classList.toggle('is-invalid', !isValid);
    input.setAttribute('aria-invalid', String(!isValid));

    let feedback = input.parentElement.querySelector('.invalid-feedback');
    if (!feedback) {
      feedback = document.createElement('div');
      feedback.className = 'invalid-feedback';
      input.parentElement.appendChild(feedback);
    }
    feedback.textContent = message || 'Revisa este campo.';
    return isValid;
  }

  function validEmail(email) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
  }

  function ageFrom(dateString) {
    const today = new Date();
    const birth = new Date(dateString);
    let age = today.getFullYear() - birth.getFullYear();
    const m = today.getMonth() - birth.getMonth();
    if (m < 0 || (m === 0 && today.getDate() < birth.getDate())) age--;
    return age;
  }

  function strongPassword(password) {
    return password.length >= 8 && password.length <= 18 && /[A-Z]/.test(password) && /[a-z]/.test(password) && /\d/.test(password) && /[^A-Za-z0-9]/.test(password);
  }

  const registerForm = document.getElementById('registerForm');
  if (registerForm) {
    registerForm.addEventListener('submit', function (e) {
      let ok = true;
      const fullName = document.getElementById('id_nombre_completo');
      const username = document.getElementById('id_username');
      const email = document.getElementById('id_email');
      const birthdate = document.getElementById('id_fecha_nacimiento');
      const password = document.getElementById('id_password');
      const confirmPassword = document.getElementById('id_confirm_password');

      ok = setValidationState(fullName, fullName.value.trim().length >= 5, 'Ingresa tu nombre completo.') && ok;
      ok = setValidationState(username, username.value.trim().length >= 4, 'El usuario debe tener al menos 4 caracteres.') && ok;
      ok = setValidationState(email, validEmail(email.value.trim()), 'Ingresa un correo válido.') && ok;
      ok = setValidationState(birthdate, birthdate.value && ageFrom(birthdate.value) >= 13, 'Debes tener al menos 13 años.') && ok;
      ok = setValidationState(password, strongPassword(password.value), 'Debe incluir mayúscula, minúscula, número y símbolo.') && ok;
      ok = setValidationState(confirmPassword, confirmPassword.value === password.value && confirmPassword.value !== '', 'Las contraseñas deben coincidir.') && ok;

      if (!ok) e.preventDefault();
    });
  }

  const loginForm = document.getElementById('loginForm');
  if (loginForm) {
    loginForm.addEventListener('submit', function (e) {
      let ok = true;
      const email = document.getElementById('id_email');
      const password = document.getElementById('id_password');
      ok = setValidationState(email, validEmail(email.value.trim()), 'Ingresa un correo válido.') && ok;
      ok = setValidationState(password, password.value.trim().length >= 8, 'La contraseña debe tener al menos 8 caracteres.') && ok;
      if (!ok) e.preventDefault();
    });
  }

  const recoveryForm = document.getElementById('recoveryForm');
  if (recoveryForm) {
    recoveryForm.addEventListener('submit', function (e) {
      const email = document.getElementById('id_email');
      if (!setValidationState(email, validEmail(email.value.trim()), 'Ingresa un correo válido.')) {
        e.preventDefault();
      }
    });
  }

  const profileForm = document.getElementById('profileForm');
  if (profileForm) {
    profileForm.addEventListener('submit', function (e) {
      let ok = true;
      const fullName = document.getElementById('id_nombre_completo');
      const username = document.getElementById('id_username');
      const email = document.getElementById('id_email');
      const birthdate = document.getElementById('id_fecha_nacimiento');

      ok = setValidationState(fullName, fullName.value.trim().length >= 5, 'Ingresa un nombre válido.') && ok;
      ok = setValidationState(username, username.value.trim().length >= 4, 'Ingresa un usuario válido.') && ok;
      ok = setValidationState(email, validEmail(email.value.trim()), 'Ingresa un correo válido.') && ok;
      if (birthdate.value) {
        ok = setValidationState(birthdate, ageFrom(birthdate.value) >= 13, 'La edad mínima es 13 años.') && ok;
      }
      if (!ok) e.preventDefault();
    });
  }

  const productForm = document.getElementById('productForm');
  if (productForm) {
    productForm.addEventListener('submit', function (e) {
      let ok = true;
      ['id_nombre', 'id_categoria', 'id_precio', 'id_stock'].forEach(function (fieldId) {
        const input = document.getElementById(fieldId);
        const isValid = input && String(input.value).trim() !== '';
        ok = setValidationState(input, isValid, 'Campo obligatorio.') && ok;
      });
      if (!ok) e.preventDefault();
    });
  }

  const checkoutForm = document.getElementById('checkoutForm');
  if (checkoutForm) {
    checkoutForm.addEventListener('submit', function (e) {
      let ok = true;
      const name = document.getElementById('id_nombre');
      const phone = document.getElementById('id_telefono');
      const address = document.getElementById('id_direccion');
      const payment = document.getElementById('id_metodo_pago');
      ok = setValidationState(name, name.value.trim().length >= 5, 'Ingresa tu nombre completo.') && ok;
      ok = setValidationState(phone, phone.value.trim().length >= 8, 'Ingresa un teléfono válido.') && ok;
      ok = setValidationState(address, address.value.trim().length >= 8, 'Ingresa una dirección de despacho válida.') && ok;
      ok = setValidationState(payment, payment.value !== '', 'Selecciona un método de pago.') && ok;
      if (!ok) e.preventDefault();
    });
  }
})();
