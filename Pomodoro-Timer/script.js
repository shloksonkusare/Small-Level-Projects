let timerInterval = null;
let isRunning = false;
let isFocus = true;
let timeLeft = 0;
let sessionsCompleted = 0;

const timerDisplay = document.getElementById("timer");
const modeDisplay = document.getElementById("mode");
const sessionsDisplay = document.getElementById("sessions");
const alarm = document.getElementById("alarm");

const hoursSlider = document.getElementById("hours");
const minutesSlider = document.getElementById("minutes");
const hoursValue = document.getElementById("hoursValue");
const minutesValue = document.getElementById("minutesValue");

function formatTime(seconds) {
    const h = Math.floor(seconds / 3600);
    const m = Math.floor((seconds % 3600) / 60);
    const s = seconds % 60;

    return `${h.toString().padStart(2, "0")}:${m.toString().padStart(2, "0")}:${s.toString().padStart(2, "0")}`;
}

function updatePreview() {
    hoursValue.textContent = hoursSlider.value;
    minutesValue.textContent = minutesSlider.value;

    if (!isRunning) {
        const total = hoursSlider.value * 3600 + minutesSlider.value * 60;
        timeLeft = total;
        timerDisplay.textContent = formatTime(timeLeft);
    }
}

function startTimer() {
    if (isRunning || timeLeft <= 0) return;

    isRunning = true;
    timerInterval = setInterval(() => {
        timeLeft--;
        timerDisplay.textContent = formatTime(timeLeft);

        if (timeLeft <= 0) {
            clearInterval(timerInterval);
            isRunning = false;
            alarm.play();

            if (isFocus) {
                sessionsCompleted++;
                sessionsDisplay.textContent = sessionsCompleted;
                isFocus = false;
                modeDisplay.textContent = "Break";
                timeLeft = 5 * 60;
            } else {
                isFocus = true;
                modeDisplay.textContent = "Focus";
                timeLeft = hoursSlider.value * 3600 + minutesSlider.value * 60;
            }

            timerDisplay.textContent = formatTime(timeLeft);
        }
    }, 1000);
}

function pauseTimer() {
    clearInterval(timerInterval);
    isRunning = false;
}

function resetTimer() {
    clearInterval(timerInterval);
    isRunning = false;
    isFocus = true;
    modeDisplay.textContent = "Focus";
    updatePreview();
}

hoursSlider.addEventListener("input", updatePreview);
minutesSlider.addEventListener("input", updatePreview);

document.getElementById("start").addEventListener("click", startTimer);
document.getElementById("pause").addEventListener("click", pauseTimer);
document.getElementById("reset").addEventListener("click", resetTimer);

updatePreview();
