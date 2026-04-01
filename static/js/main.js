document.addEventListener('DOMContentLoaded', function () {
  // --- UI Elements ---
  const overlay = document.getElementById('overlay');

  // Login Modal
  const loginModal = document.getElementById('login-modal');
  const userIcon = document.querySelector('a[href*="login"]'); // Assuming the user icon links to login
  const closeLoginBtn = document.getElementById('close-login');
  const tabBtns = document.querySelectorAll('.tab-btn');
  const tabContents = document.querySelectorAll('.tab-content');

  // Cart Sidebar
  const cartSidebar = document.getElementById('cart-sidebar');
  const cartIcon = document.querySelector('a[href*="carrinho"]'); // Assuming cart icon links to cart
  const closeCartBtn = document.getElementById('close-cart');

  // Favorites Sidebar
  const favoritesSidebar = document.getElementById('favorites-sidebar');
  const favoritesIcon = document.querySelector('a[href*="favoritos"]'); // Assuming favorites icon links to favorites
  const closeFavoritesBtn = document.getElementById('close-favorites');

  // Close buttons inside empty states
  const closeSidebarBtns = document.querySelectorAll('.close-sidebar-btn');

  // --- Functions ---

  function openModal(modal) {
    if (!modal) return;
    overlay.classList.add('active');
    modal.classList.add('active');
    document.body.style.overflow = 'hidden'; // Prevent background scrolling
  }

  function closeModal(modal) {
    if (!modal) return;
    overlay.classList.remove('active');
    modal.classList.remove('active');
    document.body.style.overflow = '';
  }

  function openSidebar(sidebar) {
    if (!sidebar) return;
    overlay.classList.add('active');
    sidebar.classList.add('active');
    document.body.style.overflow = 'hidden';
  }

  function closeSidebar(sidebar) {
    if (!sidebar) return;
    overlay.classList.remove('active');
    sidebar.classList.remove('active');
    document.body.style.overflow = '';
  }

  function closeAll() {
    if (loginModal) closeModal(loginModal);
    if (cartSidebar) closeSidebar(cartSidebar);
    if (favoritesSidebar) closeSidebar(favoritesSidebar);
  }

  // --- Event Listeners ---

  // Login Modal
  if (userIcon) {
    userIcon.addEventListener('click', function (e) {
      e.preventDefault();
      openModal(loginModal);
    });
  }

  if (closeLoginBtn) {
    closeLoginBtn.addEventListener('click', () => closeModal(loginModal));
  }

  // Tab Switching
  tabBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      // Remove active class from all
      tabBtns.forEach(b => b.classList.remove('active'));
      tabContents.forEach(c => c.classList.remove('active'));

      // Add active class to clicked
      btn.classList.add('active');
      const tabId = btn.dataset.tab;
      document.getElementById(`${tabId}-tab`).classList.add('active');
    });
  });

  // Cart Sidebar
  if (cartIcon) {
    cartIcon.addEventListener('click', function (e) {
      e.preventDefault();
      openSidebar(cartSidebar);
    });
  }

  if (closeCartBtn) {
    closeCartBtn.addEventListener('click', () => closeSidebar(cartSidebar));
  }

  // Favorites Sidebar
  if (favoritesIcon) {
    favoritesIcon.addEventListener('click', function (e) {
      e.preventDefault();
      openSidebar(favoritesSidebar);
    });
  }

  if (closeFavoritesBtn) {
    closeFavoritesBtn.addEventListener('click', () => closeSidebar(favoritesSidebar));
  }

  // General Close Actions
  if (overlay) {
    overlay.addEventListener('click', closeAll);
  }

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      closeAll();
    }
  });

  closeSidebarBtns.forEach(btn => {
    btn.addEventListener('click', closeAll);
  });

  // --- Other Existing Logic (Preserved) ---

  // Close alert messages
  const closeButtons = document.querySelectorAll('.close-alert');
  closeButtons.forEach(button => {
    button.addEventListener('click', function () {
      const alert = this.parentElement;
      alert.style.animation = 'slideOut 0.3s ease';
      setTimeout(() => alert.remove(), 300);
    });
  });

  // Auto-close alerts after 5 seconds
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(alert => {
    setTimeout(() => {
      alert.style.animation = 'slideOut 0.3s ease';
      setTimeout(() => alert.remove(), 300);
    }, 5000);
  });

  // Update cart badge count
  function updateCartCount() {
    const cartBadge = document.querySelector('.cart-badge');
    if (cartBadge) {
      fetch('/api/cart/count')
        .then(response => response.json())
        .then(data => {
          cartBadge.textContent = data.count;
        })
        .catch(error => console.log('Cart count update failed'));
    }
  }

  // Form validation for checkout
  const checkoutForm = document.getElementById('checkout-form');
  if (checkoutForm) {
    checkoutForm.addEventListener('submit', function (e) {
      const endereco = document.getElementById('endereco').value;
      const cep = document.getElementById('cep').value;
      const cidade = document.getElementById('cidade').value;
      const estado = document.getElementById('estado').value;
      const telefone = document.getElementById('telefone').value;

      if (!endereco || !cep || !cidade || !estado || !telefone) {
        e.preventDefault();
        alert('Por favor, preencha todos os campos obrigatórios.');
        return false;
      }

      const cepRegex = /^\d{5}-?\d{3}$/;
      if (!cepRegex.test(cep)) {
        e.preventDefault();
        alert('CEP inválido. Use o formato: 00000-000');
        return false;
      }

      return true;
    });
  }

  // CEP auto-format
  const cepInput = document.getElementById('cep');
  if (cepInput) {
    cepInput.addEventListener('input', function (e) {
      let value = e.target.value.replace(/\D/g, '');
      if (value.length > 5) {
        value = value.substring(0, 5) + '-' + value.substring(5, 8);
      }
      e.target.value = value;
    });
  }

  // Phone auto-format
  const telefoneInput = document.getElementById('telefone');
  if (telefoneInput) {
    telefoneInput.addEventListener('input', function (e) {
      let value = e.target.value.replace(/\D/g, '');
      if (value.length > 10) {
        value = '(' + value.substring(0, 2) + ') ' + value.substring(2, 7) + '-' + value.substring(7, 11);
      } else if (value.length > 6) {
        value = '(' + value.substring(0, 2) + ') ' + value.substring(2, 6) + '-' + value.substring(6);
      } else if (value.length > 2) {
        value = '(' + value.substring(0, 2) + ') ' + value.substring(2);
      }
      e.target.value = value;
    });
  }

  // Smooth scroll for anchor links
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
      e.preventDefault();
      const target = document.querySelector(this.getAttribute('href'));
      if (target) {
        target.scrollIntoView({
          behavior: 'smooth',
          block: 'start'
        });
      }
    });
  });

  // Help button functionality
  const helpButton = document.querySelector('.help-button');
  if (helpButton) {
    helpButton.addEventListener('click', function () {
      alert('Como podemos ajudar?\n\n📞 (11) 9999-9999\n✉️ contato@bookstore.com\n\nHorário: Seg-Sex, 9h-18h');
    });
  }

  // Quantity controls for cart
  document.querySelectorAll('.quantity-minus, .quantity-plus').forEach(button => {
    button.addEventListener('click', function () {
      const input = this.parentElement.querySelector('input');
      let value = parseInt(input.value);

      if (this.classList.contains('quantity-minus') && value > 1) {
        value--;
      } else if (this.classList.contains('quantity-plus')) {
        value++;
      }

      input.value = value;
      updateCartItemTotal(input.dataset.itemId, value);
    });
  });

  function updateCartItemTotal(itemId, quantity) {
    fetch(`/api/cart/update/${itemId}`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ quantity: quantity })
    })
      .then(response => response.json())
      .then(data => {
        updateCartTotals(data);
      })
      .catch(error => console.error('Error updating cart:', error));
  }

  function updateCartTotals(data) {
    const subtotalElement = document.querySelector('.subtotal-amount');
    const totalElement = document.querySelector('.total-amount');

    if (subtotalElement) subtotalElement.textContent = `R$ ${data.subtotal.toFixed(2)}`;
    if (totalElement) totalElement.textContent = `R$ ${data.total.toFixed(2)}`;
  }

  // Add to cart animation and logic
  document.querySelectorAll('form[action*="adicionar_carrinho"]').forEach(form => {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      const button = this.querySelector('button[type="submit"]');
      const originalText = button.textContent;
      const url = this.action;

      button.textContent = '...';
      button.disabled = true;

      fetch(url, {
        method: 'POST',
        headers: {
          'X-Requested-With': 'XMLHttpRequest'
        }
      })
        .then(response => response.json())
        .then(data => {
          if (data.success) {
            button.textContent = '✓';
            setTimeout(() => {
              button.textContent = originalText;
              button.disabled = false;
            }, 1500);

            // Update Cart UI
            updateCartCount();
            updateCartSidebar();

            // Open Sidebar
            openSidebar(cartSidebar);
          }
        })
        .catch(error => {
          console.error('Error:', error);
          button.textContent = originalText;
          button.disabled = false;
          // Fallback to normal submit if error
          // this.submit(); 
        });
    });
  });

  function updateCartSidebar() {
    fetch('/api/cart')
      .then(res => res.json())
      .then(data => {
        const list = document.querySelector('.cart-items-list');
        const emptyState = document.querySelector('.sidebar-content.empty-state');
        const populatedState = document.querySelector('.sidebar-content.populated-state');
        const sidebarHeader = document.querySelector('#cart-sidebar h3');

        if (sidebarHeader) sidebarHeader.innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path><line x1="3" y1="6" x2="21" y2="6"></line><path d="M16 10a4 4 0 0 1-8 0"></path></svg> Carrinho (${data.count})`;

        if (data.count === 0) {
          if (emptyState) emptyState.style.display = 'block';
          if (populatedState) populatedState.style.display = 'none';
        } else {
          if (emptyState) emptyState.style.display = 'none';
          if (populatedState) populatedState.style.display = 'block';

          if (list) {
            list.innerHTML = data.items.map(item => `
                        <div class="sidebar-cart-item">
                            <img src="${item.imagem_url || 'https://via.placeholder.com/60x80'}" alt="${item.titulo}">
                            <div class="sidebar-item-details">
                                <h4>${item.titulo}</h4>
                                <p>${item.quantidade}x MT ${item.preco.toFixed(2)}</p>
                            </div>
                        </div>
                    `).join('');
          }

          // Update totals
          document.querySelector('.cart-total-row:last-child span:last-child').textContent = `MT ${data.total.toFixed(2)}`;
          document.querySelector('.cart-total-row:first-child span:last-child').textContent = `MT ${data.total.toFixed(2)}`;
        }
      });
  }

  // Initial load
  updateCartSidebar();

  // Image lazy loading
  if ('IntersectionObserver' in window) {
    const imageObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const img = entry.target;
          img.src = img.dataset.src;
          img.classList.add('loaded');
          observer.unobserve(img);
        }
      });
    });

    document.querySelectorAll('img[data-src]').forEach(img => {
      imageObserver.observe(img);
    });
  }
});

// Add slideOut animation style
const style = document.createElement('style');
style.textContent = `
    @keyframes slideOut {
        from { transform: translateX(0); opacity: 1; }
        to { transform: translateX(100%); opacity: 0; }
    }
`;
document.head.appendChild(style);

console.log('BookStore JS loaded successfully!');