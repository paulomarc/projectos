// ========================================
// ADMIN DASHBOARD JAVASCRIPT
// ========================================

document.addEventListener('DOMContentLoaded', function () {
  // Auto-fechar alertas após 5 segundos
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(alert => {
    setTimeout(() => {
      alert.style.opacity = '0';
      alert.style.transform = 'translateY(-20px)';
      setTimeout(() => alert.remove(), 300);
    }, 5000);
  });

  // Confirmação antes de deletar
  const deleteForms = document.querySelectorAll('form[action*="deletar"]');
  deleteForms.forEach(form => {
    form.addEventListener('submit', function (e) {
      if (!confirm('Tem certeza que deseja deletar este item?')) {
        e.preventDefault();
      }
    });
  });

  // Adicionar loading state aos botões de submit
  const submitButtons = document.querySelectorAll('button[type="submit"]');
  submitButtons.forEach(button => {
    button.addEventListener('click', function () {
      const form = this.closest('form');
      if (form && form.checkValidity()) {
        this.disabled = true;
        this.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Processando...';

        // Re-enable após 3 segundos caso não submeta
        setTimeout(() => {
          this.disabled = false;
          this.innerHTML = this.getAttribute('data-original-text') || 'Salvar';
        }, 3000);
      }
    });
  });
});

// Funções globais para modais
function openModal(modalId) {
  const modal = document.getElementById(modalId);
  if (modal) {
    modal.style.display = 'flex';
    document.body.style.overflow = 'hidden';
  }
}

function closeModal(modalId) {
  const modal = document.getElementById(modalId);
  if (modal) {
    modal.style.display = 'none';
    document.body.style.overflow = 'auto';
  }
}

// Fechar modal ao clicar fora
window.addEventListener('click', function (event) {
  if (event.target.classList.contains('modal')) {
    event.target.style.display = 'none';
    document.body.style.overflow = 'auto';
  }
});

// Fechar modal com ESC
document.addEventListener('keydown', function (event) {
  if (event.key === 'Escape') {
    const modals = document.querySelectorAll('.modal');
    modals.forEach(modal => {
      if (modal.style.display === 'flex') {
        modal.style.display = 'none';
        document.body.style.overflow = 'auto';
      }
    });
  }
});

// Validação de formulários
function validateForm(formId) {
  const form = document.getElementById(formId);
  if (!form) return false;

  const inputs = form.querySelectorAll('input[required], select[required], textarea[required]');
  let isValid = true;

  inputs.forEach(input => {
    if (!input.value.trim()) {
      isValid = false;
      input.style.borderColor = 'var(--danger-color)';

      // Remover efeito de erro após input
      input.addEventListener('input', function () {
        this.style.borderColor = '';
      }, { once: true });
    }
  });

  return isValid;
}

// Formatar número como moeda
function formatCurrency(value) {
  return new Intl.NumberFormat('pt-MZ', {
    style: 'currency',
    currency: 'MZN'
  }).format(value);
}

// Formatar data
function formatDate(dateString) {
  const date = new Date(dateString);
  return new Intl.DateTimeFormat('pt-BR', {
    day: '2-digit',
    month: '2-digit',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  }).format(date);
}

// Debounce para search inputs
function debounce(func, wait) {
  let timeout;
  return function executedFunction(...args) {
    const later = () => {
      clearTimeout(timeout);
      func(...args);
    };
    clearTimeout(timeout);
    timeout = setTimeout(later, wait);
  };
}

// Auto-submit em filtros com debounce
const searchInputs = document.querySelectorAll('input[name="busca"]');
searchInputs.forEach(input => {
  input.addEventListener('keyup', debounce(function () {
    this.closest('form').submit();
  }, 500));
});

// Preview de imagem antes de upload
function previewImage(input, previewId) {
  const preview = document.getElementById(previewId);
  if (input.files && input.files[0]) {
    const reader = new FileReader();

    reader.onload = function (e) {
      if (preview) {
        preview.src = e.target.result;
        preview.style.display = 'block';
      }
    };

    reader.readAsDataURL(input.files[0]);
  }
}

// Copiar texto para clipboard
function copyToClipboard(text) {
  navigator.clipboard.writeText(text).then(() => {
    showToast('Copiado para área de transferência!', 'success');
  }).catch(err => {
    console.error('Erro ao copiar:', err);
  });
}

// Mostrar toast notification
function showToast(message, type = 'info') {
  const toast = document.createElement('div');
  toast.className = `alert alert-${type}`;
  toast.innerHTML = `
        <i class="fas fa-${type === 'success' ? 'check-circle' : 'info-circle'}"></i>
        <span>${message}</span>
    `;

  const container = document.querySelector('.flash-messages') || document.body;
  container.appendChild(toast);

  setTimeout(() => {
    toast.style.opacity = '0';
    toast.style.transform = 'translateY(-20px)';
    setTimeout(() => toast.remove(), 300);
  }, 3000);
}

// Atualizar contadores em tempo real
function updateCounters() {
  // Pode ser expandido para fazer polling de dados
  console.log('Atualizando contadores...');
}

// Exportar dados da tabela para CSV
function exportTableToCSV(tableId, filename = 'export.csv') {
  const table = document.getElementById(tableId);
  if (!table) return;

  let csv = [];
  const rows = table.querySelectorAll('tr');

  rows.forEach(row => {
    const cols = row.querySelectorAll('td, th');
    const rowData = Array.from(cols).map(col => {
      return '"' + col.textContent.trim().replace(/"/g, '""') + '"';
    });
    csv.push(rowData.join(','));
  });

  const csvString = csv.join('\n');
  const blob = new Blob([csvString], { type: 'text/csv;charset=utf-8;' });
  const link = document.createElement('a');

  if (link.download !== undefined) {
    const url = URL.createObjectURL(blob);
    link.setAttribute('href', url);
    link.setAttribute('download', filename);
    link.style.visibility = 'hidden';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  }
}

// Inicializar tooltips (se usar biblioteca de tooltips)
function initTooltips() {
  const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
  // Implementar tooltips aqui se necessário
}

console.log('Admin Dashboard JS carregado com sucesso!');
