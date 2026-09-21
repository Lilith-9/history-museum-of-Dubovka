document.addEventListener('DOMContentLoaded', function() {
    // Автоматическое скрытие сообщений
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.transition = 'opacity 0.5s';
            alert.style.opacity = '0';
            setTimeout(() => {
                alert.remove();
            }, 500);
        }, 5000);
    });

    // Подсветка активного раздела
    const sectionButtons = document.querySelectorAll('.section-item');
    sectionButtons.forEach(btn => {
        btn.addEventListener('click', function() {
            sectionButtons.forEach(b => b.classList.remove('active'));
            this.classList.add('active');
        });
    });

    // Подтверждение удаления
    const deleteButtons = document.querySelectorAll('.delete-confirm');
    deleteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('Вы уверены, что хотите удалить этот экспонат? Это действие нельзя отменить.')) {
                e.preventDefault();
            }
        });
    });
});

// Добавление стилей для сообщений
const style = document.createElement('style');
style.textContent = `
    .messages {
        margin-bottom: 20px;
    }
    
    .alert {
        padding: 15px;
        border-radius: 8px;
        margin-bottom: 10px;
        animation: slideIn 0.3s ease-out;
    }
    
    @keyframes slideIn {
        from {
            transform: translateY(-20px);
            opacity: 0;
        }
        to {
            transform: translateY(0);
            opacity: 1;
        }
    }
    
    .alert-success {
        background: #d4edda;
        color: #155724;
        border: 1px solid #c3e6cb;
    }
    
    .alert-error {
        background: #f8d7da;
        color: #721c24;
        border: 1px solid #f5c6cb;
    }
    
    .alert-warning {
        background: #fff3cd;
        color: #856404;
        border: 1px solid #ffeeba;
    }
    
    .alert-info {
        background: #d1ecf1;
        color: #0c5460;
        border: 1px solid #bee5eb;
    }
`;
document.head.appendChild(style);

// ============ СВОРАЧИВАНИЕ САЙДБАРА ============
document.addEventListener('DOMContentLoaded', function() {
    const sidebar = document.getElementById('sidebar');
    const toggleBtn = document.getElementById('sidebarToggle');

    if (!sidebar || !toggleBtn) return;

    const toggleText = toggleBtn.querySelector('.toggle-text');

    // Функция установки текста кнопки
    function updateButtonText(collapsed) {
        toggleText.textContent = collapsed ? 'Развернуть' : 'Свернуть';
        toggleBtn.title = collapsed ? 'Развернуть разделы' : 'Свернуть разделы';
    }

    // Восстанавливаем состояние из localStorage
    const isCollapsed = localStorage.getItem('sidebarCollapsed') === 'true';
    if (isCollapsed) {
        sidebar.classList.add('collapsed');
        updateButtonText(true);
    }

    // Клик по кнопке
    toggleBtn.addEventListener('click', function() {
        sidebar.classList.toggle('collapsed');
        const collapsed = sidebar.classList.contains('collapsed');
        updateButtonText(collapsed);
        localStorage.setItem('sidebarCollapsed', String(collapsed));
    });



});
