const examSize = document.getElementById('examSize');
const examMinutes = document.getElementById('examMinutes');
const startExamButton = document.getElementById('startExam');
const submitExamButton = document.getElementById('submitExam');
const examTimer = document.getElementById('examTimer');
const examScore = document.getElementById('examScore');
const examPaper = document.getElementById('examPaper');

let activeExam = [];
let deadline = 0;
let timerId = null;
let submitted = false;

function shuffle(items) {
    return [...items].sort(() => Math.random() - 0.5);
}

function startExam() {
    const size = Math.min(Number(examSize.value), EXAM_QUESTIONS.length);
    activeExam = shuffle(EXAM_QUESTIONS).slice(0, size);
    submitted = false;
    deadline = Date.now() + Number(examMinutes.value) * 60 * 1000;
    renderPaper();
    updateTimer();
    clearInterval(timerId);
    timerId = setInterval(updateTimer, 1000);
}

function renderPaper() {
    examScore.textContent = `0 / ${activeExam.length}`;
    examPaper.innerHTML = activeExam.map((question, qIndex) => `
        <article class="exam-question" data-index="${qIndex}">
            <div class="q-meta">
                <span>${question.category}</span>
                <span>${question.difficulty || '基础'}</span>
                <span>${question.qtype || '概念题'}</span>
            </div>
            <h2>${qIndex + 1}. ${escapeHtml(question.q)}</h2>
            <div class="quiz-options">
                ${question.options.map((option, oIndex) => `
                    <label class="quiz-option">
                        <input type="radio" name="exam-${qIndex}" value="${oIndex}">
                        <span>${escapeHtml(option)}</span>
                    </label>
                `).join('')}
            </div>
            <div class="quiz-explain">${escapeHtml(question.explain)}</div>
        </article>
    `).join('');
}

function updateTimer() {
    if (!activeExam.length || submitted) return;
    const remaining = Math.max(0, deadline - Date.now());
    const minutes = Math.floor(remaining / 60000);
    const seconds = Math.floor((remaining % 60000) / 1000);
    examTimer.textContent = `剩余 ${minutes}:${String(seconds).padStart(2, '0')}`;
    if (remaining === 0) {
        submitExam();
    }
}

function submitExam() {
    if (!activeExam.length || submitted) return;
    submitted = true;
    clearInterval(timerId);

    let correct = 0;
    activeExam.forEach((question, qIndex) => {
        const selected = examPaper.querySelector(`input[name="exam-${qIndex}"]:checked`);
        const answer = selected ? Number(selected.value) : -1;
        if (answer === question.answer) correct++;

        const card = examPaper.querySelector(`[data-index="${qIndex}"]`);
        card?.querySelectorAll('.quiz-option').forEach((option, optionIndex) => {
            option.classList.add('disabled');
            if (optionIndex === question.answer) option.classList.add('correct');
            if (optionIndex === answer && answer !== question.answer) option.classList.add('wrong');
        });
        card?.querySelector('.quiz-explain')?.classList.add('show');
    });

    const percent = Math.round((correct / activeExam.length) * 100);
    examTimer.textContent = `已提交，得分 ${percent}%`;
    examScore.textContent = `${correct} / ${activeExam.length}`;
}

function escapeHtml(value) {
    return String(value)
        .replaceAll('&', '&amp;')
        .replaceAll('<', '&lt;')
        .replaceAll('>', '&gt;')
        .replaceAll('"', '&quot;')
        .replaceAll("'", '&#39;');
}

startExamButton.addEventListener('click', startExam);
submitExamButton.addEventListener('click', submitExam);
