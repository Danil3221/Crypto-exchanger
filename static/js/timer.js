let updateInterval = null;
let currentTimer = 15;
let cacheKey = null;
const CACHE_DURATION = 15000;
const rateCache = {};

async function updateRate() {
    const from = document.getElementById('id_from_currency').value;
    const to = document.getElementById('id_to_currency').value;
    const amount = document.getElementById('id_from_amount').value;

    if (!from || !to || !amount) {
        document.getElementById('rate-display').style.display = 'none';
        document.getElementById('id_to_amount').value = '';
        // return;
    }

    document.getElementById('rate-display').style.display = 'inline-flex';
    const newCacheKey = `${from}_${to}`;
    const cached = rateCache[newCacheKey];
    let rate;

    try {
        if (!cached || Date.now() - cached.timestamp > CACHE_DURATION || cacheKey !== newCacheKey) {
            if (from === to) {
                throw new Error(`Исходная и целевая валюты не могут совпадать!`);
            }
            const response = await fetch(`/get_rate/${from}/${to}/`);
            const data = await response.json();
            if (data.error) throw new Error(data.error);
            const rate = data.inverse ? (1 / data.rate).toFixed(8) : data.rate;
            const rateText = `1 ${data.base} = ${data.rate.toFixed(8)} ${data.quote}`;

            rateCache[newCacheKey] = {
                rate: rate,
                timestamp: Date.now()
            };
            const received = data.is_reversed
            ? (amount / data.rate).toFixed(8)
            : (amount * data.rate).toFixed(8);
            // Обновляем только при изменении курса
            updateRateDisplay(rateText);

            cacheKey = newCacheKey;
            currentTimer = 15;
            startTimer();
            updateAmountDisplay(amount, rate, to);
        } else {
            rate = cached.rate;
            updateAmountDisplay(amount, rate, to);

        }

        // Всегда обновляем сумму



    } catch (e) {
        clearInterval(updateInterval);
        if (e.message === `Invalid currency pair`) {
            document.getElementById('rate-text').textContent = `Неверная валютная пара`
        } else {
            document.getElementById('rate-text').textContent = `${e.message}`;
        }
        document.getElementById('id_to_amount').value = '';
    }

}

function updateRateDisplay(rateInfo) {
    const rateText = document.getElementById('rate-text');
    if (!rateText) {
        // Первоначальное создание элементов
        document.getElementById('rate-display').innerHTML = `
            <div class="timer-container">
                <div class="timer-wrapper" id="timer-wrapper">
                    <svg class="timer-circle">
                        <circle class="background" cx="20" cy="20" r="18"/>
                        <circle class="progress" cx="20" cy="20" r="18"/>
                    </svg>
                    <div class="timer-text" id="timer-text">15</div>
                </div>
                <span id="rate-text">${rateInfo}</span>
            </div>
        `;
    } else {
        rateText.textContent = `${rateInfo}`;
    }
}

function updateAmountDisplay(amount, rate, to) {
    // 1. Выносим обновление значения в отдельную функцию
    const updateField = () => {
        const received = (amount * rate).toFixed(8);
        document.getElementById('id_to_amount').value = received;
    };

    // 2. Обновляем поле сразу
    updateField();

    // 3. Вешаем обработчик ТОЛЬКО ОДИН РАЗ
    const form = document.getElementById('exchangeForm');
    if (!form._handlerAdded) { // Защита от дублирования
        form.addEventListener('submit', function(event) {
            event.preventDefault(); // Важно!
            updateField();
            this.submit(); // Ручная отправка после обновления

        });
        form._handlerAdded = true;
    }
}

function startTimer() {
    if (updateInterval) clearInterval(updateInterval);

    const progress = document.querySelector('.progress');
    const timerText = document.getElementById('timer-text');

    const updateDisplay = () => {
        currentTimer--;

        if (currentTimer <= 0) {
            clearInterval(updateInterval);
            if (progress) {
                progress.style.strokeDasharray = 0
            }
            setTimeout(() => {
                currentTimer = 15;
                updateRate();
            }, 500);

        }

        // Обновление только текста и прогресса
        if (timerText) timerText.textContent = `${currentTimer}`;

        if (progress) {
            const circumference = 2 * Math.PI * 18;
            const offset = circumference * (1 - currentTimer / 15);
            progress.style.strokeDasharray = circumference;
            progress.style.strokeDashoffset = offset;
        }
    };

    // Инициализация прогресса
    if (progress) {
        const circumference = 2 * Math.PI * 18;
        progress.style.strokeDasharray = `${circumference} ${circumference}`;
        progress.style.strokeDashoffset = circumference;
    }

    updateInterval = setInterval(updateDisplay, 1000);
}

// Остальной код без изменений
document.getElementById('id_from_currency').addEventListener('change', updateRate);
document.getElementById('id_to_currency').addEventListener('change', updateRate);
document.getElementById('id_from_amount').addEventListener('input', updateRate);
updateRate();