// QUESTIONS is set by the template before this script loads:
//   <script>const QUESTIONS = {{ questions | safe }};</script>
//   <script src="/static/js/quiz.js"></script>

const QUIZ_STORAGE_KEY = 'netlab_quiz_history';

let activeQuestions = [...QUESTIONS];
let currentQ = 0;
let score = { correct: 0, wrong: 0 };
let answers = [];
let answered = [];

const categoryFilter = document.getElementById('categoryFilter');
const modeFilter = document.getElementById('modeFilter');
const difficultyFilter = document.getElementById('difficultyFilter');
const typeFilter = document.getElementById('typeFilter');
const skillFilter = document.getElementById('skillFilter');
const resetWrongBtn = document.getElementById('resetWrongBtn');
const quizInsights = document.getElementById('quizInsights');

function questionKey(q) {
    return `${q.category}::${q.q}`;
}

function loadHistory() {
    try {
        return JSON.parse(localStorage.getItem(QUIZ_STORAGE_KEY)) || {};
    } catch {
        return {};
    }
}

function saveHistory(history) {
    localStorage.setItem(QUIZ_STORAGE_KEY, JSON.stringify(history));
}

function initFilters() {
    const categories = [...new Set(QUESTIONS.map((q) => q.category))].sort((a, b) => a.localeCompare(b, 'zh-CN'));
    categoryFilter.innerHTML = '<option value="all">全部分类</option>' + categories.map((category) => (
        `<option value="${category}">${category}</option>`
    )).join('');
    const difficulties = [...new Set(QUESTIONS.map((q) => q.difficulty || '基础'))];
    difficultyFilter.innerHTML = '<option value="all">全部难度</option>' + difficulties.map((item) => (
        `<option value="${item}">${item}</option>`
    )).join('');
    const types = [...new Set(QUESTIONS.map((q) => q.qtype || '概念题'))].sort((a, b) => a.localeCompare(b, 'zh-CN'));
    typeFilter.innerHTML = '<option value="all">全部题型</option>' + types.map((item) => (
        `<option value="${item}">${item}</option>`
    )).join('');
    const skills = [...new Set(QUESTIONS.flatMap((q) => q.skills || []))].sort((a, b) => a.localeCompare(b, 'zh-CN'));
    skillFilter.innerHTML = '<option value="all">全部技能</option>' + skills.map((item) => (
        `<option value="${item}">${item}</option>`
    )).join('');
}

function buildActiveQuestions() {
    const history = loadHistory();
    const category = categoryFilter.value || 'all';
    const mode = modeFilter.value || 'all';
    const difficulty = difficultyFilter.value || 'all';
    const qtype = typeFilter.value || 'all';
    const skill = skillFilter.value || 'all';

    activeQuestions = QUESTIONS.filter((q) => {
        const record = history[questionKey(q)];
        const categoryMatches = category === 'all' || q.category === category;
        const difficultyMatches = difficulty === 'all' || (q.difficulty || '基础') === difficulty;
        const typeMatches = qtype === 'all' || (q.qtype || '概念题') === qtype;
        const skillMatches = skill === 'all' || (q.skills || []).includes(skill);
        const modeMatches =
            mode === 'all' ||
            (mode === 'wrong' && record?.lastCorrect === false) ||
            (mode === 'unseen' && !record);
        return categoryMatches && difficultyMatches && typeMatches && skillMatches && modeMatches;
    });

    currentQ = 0;
    score = { correct: 0, wrong: 0 };
    answers = new Array(activeQuestions.length).fill(-1);
    answered = new Array(activeQuestions.length).fill(false);
}

function renderInsights() {
    const history = loadHistory();
    const stats = {};
    Object.entries(history).forEach(([key, record]) => {
        const category = key.split('::')[0];
        stats[category] ??= { attempts: 0, wrong: 0 };
        stats[category].attempts += record.attempts || 0;
        stats[category].wrong += record.wrong || 0;
    });

    const weak = Object.entries(stats)
        .filter(([, item]) => item.attempts > 0)
        .sort((a, b) => (b[1].wrong / b[1].attempts) - (a[1].wrong / a[1].attempts))
        .slice(0, 4);

    const wrongCount = Object.values(history).filter((record) => record.lastCorrect === false).length;
    const doneCount = Object.keys(history).length;
    const weakHtml = weak.length
        ? weak.map(([category, item]) => `<span class="concept-tag">${category} 错误 ${item.wrong}/${item.attempts}</span>`).join('')
        : '<span class="concept-tag">暂无薄弱项</span>';

    quizInsights.innerHTML = `
        <div class="route-row">
            <span>已练习 ${doneCount} / ${QUESTIONS.length} 题 · 当前错题 ${wrongCount} 题</span>
            <strong>${activeQuestions.length} 题待练</strong>
        </div>
        <div class="concept-tags">${weakHtml}</div>
    `;
}

function applyFilters() {
    buildActiveQuestions();
    renderInsights();
    document.getElementById('quizQuestion').style.display = '';
    document.querySelector('.quiz-nav').style.display = '';
    document.getElementById('quizResult').classList.remove('show');
    showQuestion(0);
}

function showQuestion(index) {
    if (!activeQuestions.length) {
        document.getElementById('qNumber').textContent = '暂无题目';
        document.getElementById('qCategory').textContent = categoryFilter.value === 'all' ? '全部分类' : categoryFilter.value;
        document.getElementById('qMeta').innerHTML = '';
        document.getElementById('qText').textContent = '当前筛选条件下没有题目。可以切换分类、模式，或清空错题后重新练习。';
        document.getElementById('qOptions').innerHTML = '';
        document.getElementById('qExplain').className = 'quiz-explain';
        document.getElementById('questionCounter').textContent = '第 0 / 0 题';
        document.getElementById('quizProgressFill').style.width = '0%';
        document.getElementById('correctCount').textContent = score.correct;
        document.getElementById('wrongCount').textContent = score.wrong;
        document.getElementById('btnPrev').disabled = true;
        document.getElementById('btnNext').disabled = true;
        document.getElementById('navStatus').textContent = '';
        return;
    }

    const q = activeQuestions[index];
    document.getElementById('qNumber').textContent = `第 ${index + 1} 题`;
    document.getElementById('qCategory').textContent = q.category;
    document.getElementById('qMeta').innerHTML = `
        <span>${q.difficulty || '基础'}</span>
        <span>${q.qtype || '概念题'}</span>
        ${(q.skills || []).map((skill) => `<span>${skill}</span>`).join('')}
    `;
    document.getElementById('qText').textContent = q.q;

    const optionsDiv = document.getElementById('qOptions');
    optionsDiv.innerHTML = '';
    const letters = ['A', 'B', 'C', 'D'];

    q.options.forEach((opt, i) => {
        const div = document.createElement('div');
        div.className = 'quiz-option';
        if (answered[index]) {
            div.classList.add('disabled');
            if (i === q.answer) div.classList.add('correct');
            if (i === answers[index] && i !== q.answer) div.classList.add('wrong');
        } else {
            div.onclick = () => selectAnswer(i);
        }
        div.innerHTML = `
            <span class="option-letter">${letters[i]}</span>
            <span>${opt}</span>
        `;
        optionsDiv.appendChild(div);
    });

    const explainDiv = document.getElementById('qExplain');
    explainDiv.textContent = '💡 ' + q.explain;
    explainDiv.className = answered[index] ? 'quiz-explain show' : 'quiz-explain';

    // Update counter
    document.getElementById('questionCounter').textContent = `第 ${index + 1} / ${activeQuestions.length} 题`;
    document.getElementById('quizProgressFill').style.width = `${((index + 1) / activeQuestions.length) * 100}%`;
    document.getElementById('correctCount').textContent = score.correct;
    document.getElementById('wrongCount').textContent = score.wrong;

    // Update nav
    document.getElementById('btnPrev').disabled = index === 0;
    const btnNext = document.getElementById('btnNext');
    if (index === activeQuestions.length - 1 && answered[index]) {
        btnNext.textContent = '📊 查看结果';
        btnNext.disabled = false;
        btnNext.onclick = showResult;
    } else {
        btnNext.textContent = '下一题 ➡';
        btnNext.disabled = !answered[index];
        btnNext.onclick = nextQuestion;
    }

    document.getElementById('navStatus').textContent = answered[index] ?
        (answers[index] === q.answer ? '✓ 回答正确' : '✗ 回答错误') : '';
}

function selectAnswer(optionIndex) {
    if (answered[currentQ]) return;

    answered[currentQ] = true;
    answers[currentQ] = optionIndex;

    const q = activeQuestions[currentQ];
    const isCorrect = optionIndex === q.answer;
    if (isCorrect) {
        score.correct++;
    } else {
        score.wrong++;
    }

    const history = loadHistory();
    const key = questionKey(q);
    const record = history[key] || { attempts: 0, wrong: 0 };
    record.attempts += 1;
    if (!isCorrect) record.wrong += 1;
    record.lastCorrect = isCorrect;
    history[key] = record;
    saveHistory(history);
    renderInsights();

    showQuestion(currentQ);
}

function nextQuestion() {
    if (currentQ < activeQuestions.length - 1) {
        currentQ++;
        showQuestion(currentQ);
    }
}

function prevQuestion() {
    if (currentQ > 0) {
        currentQ--;
        showQuestion(currentQ);
    }
}

function showResult() {
    const total = activeQuestions.length;
    const percent = Math.round((score.correct / total) * 100);

    document.getElementById('quizQuestion').style.display = 'none';
    document.querySelector('.quiz-nav').style.display = 'none';

    const result = document.getElementById('quizResult');
    result.classList.add('show');
    document.getElementById('finalScore').textContent = percent + '%';
    document.getElementById('finalDetail').textContent = `答对 ${score.correct} / ${total} 题 · 答错 ${score.wrong} 题`;

    let message = '';
    if (percent >= 90) message = '🏆 太棒了！你对网络知识掌握得非常好！';
    else if (percent >= 70) message = '👏 不错！继续努力可以做得更好！';
    else if (percent >= 50) message = '📚 还需要加油！建议回顾各层知识。';
    else message = '💪 别灰心！从头开始学习，你会进步的！';

    document.getElementById('finalDetail').textContent += '\n' + message;
}

function restartQuiz() {
    buildActiveQuestions();
    renderInsights();

    document.getElementById('quizQuestion').style.display = '';
    document.querySelector('.quiz-nav').style.display = '';
    document.getElementById('quizResult').classList.remove('show');

    showQuestion(0);
}

// Init
initFilters();
buildActiveQuestions();
renderInsights();
categoryFilter.addEventListener('change', applyFilters);
modeFilter.addEventListener('change', applyFilters);
difficultyFilter.addEventListener('change', applyFilters);
typeFilter.addEventListener('change', applyFilters);
skillFilter.addEventListener('change', applyFilters);
resetWrongBtn.addEventListener('click', () => {
    const history = loadHistory();
    Object.keys(history).forEach((key) => {
        history[key].lastCorrect = true;
    });
    saveHistory(history);
    applyFilters();
});
showQuestion(0);
