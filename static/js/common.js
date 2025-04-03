document.addEventListener('DOMContentLoaded', function () {
    // Функция переключения видимости пароля
    document.querySelectorAll('.password-toggle').forEach(toggle => {
        toggle.addEventListener('click', function () {
            const input = this.closest('.input-group').querySelector('input');
            const icon = this.querySelector('i');

            if (input.type === 'password') {
                input.type = 'text';
                icon.classList.replace('bi-eye-slash', 'bi-eye');
            } else {
                input.type = 'password';
                icon.classList.replace('bi-eye', 'bi-eye-slash');
            }
        });
    });

    // Валидация формы
    document.querySelector('form').addEventListener('submit', function (e) {
        let isValid = true;

        document.querySelectorAll('.form-control').forEach(input => {
            if (!input.value.trim()) {
                const errorField = document.querySelector(`[data-field="${input.name}"]`);
                errorField.textContent = 'Это поле обязательно для заполнения';
                input.classList.add('is-invalid');
                isValid = false;
            }
        });

        if (!isValid) {
            e.preventDefault();
            this.classList.add('was-validated');
        }
    });
});

// Анимация при клике на иконку
document.querySelector('.swap-icon').addEventListener('click', () => {
    const orbits = document.querySelector('.swap-orbits');
    orbits.style.animation = 'swapOrbit 1s linear infinite';
    setTimeout(() => {
        orbits.style.animation = 'swapOrbit 3s linear infinite';
    }, 1000);
});