const subnetForm = document.getElementById('subnetForm');
const cidrInput = document.getElementById('cidrInput');
const practiceBtn = document.getElementById('practiceBtn');
const subnetResult = document.getElementById('subnetResult');
const subnetBinary = document.getElementById('subnetBinary');
const subnetExplain = document.getElementById('subnetExplain');
const subnetError = document.getElementById('subnetError');
const subnetPractice = document.getElementById('subnetPractice');
const routePracticeBtn = document.getElementById('routePracticeBtn');
const routePracticeQuestion = document.getElementById('routePracticeQuestion');
const routePracticeTable = document.getElementById('routePracticeTable');
const routePracticeExplain = document.getElementById('routePracticeExplain');

function setHidden(element, hidden) {
    element.hidden = hidden;
}

function setText(selector, value) {
    const target = document.querySelector(selector);
    if (target) target.textContent = value;
}

function showError(message) {
    subnetError.textContent = message;
    setHidden(subnetError, false);
    setHidden(subnetResult, true);
    setHidden(subnetBinary, true);
    subnetExplain.textContent = '';
}

function renderSubnet(data) {
    setHidden(subnetError, true);
    setHidden(subnetResult, false);
    setHidden(subnetBinary, false);

    const fields = [
        'ip',
        'prefix_length',
        'subnet_mask',
        'wildcard_mask',
        'network_address',
        'broadcast_address',
        'usable_range',
        'usable_hosts',
        'total_addresses',
        'host_bits',
        'binary_ip',
        'binary_mask',
    ];

    fields.forEach((field) => {
        setText(`[data-field="${field}"]`, data[field]);
    });
    subnetExplain.textContent = data.explain;
}

async function calculateSubnet(cidr) {
    const response = await fetch(`/api/subnet/calculate?cidr=${encodeURIComponent(cidr)}`);
    const data = await response.json();
    if (!response.ok) {
        throw new Error(data.error || '无法计算该 CIDR');
    }
    return data;
}

subnetForm.addEventListener('submit', async (event) => {
    event.preventDefault();
    try {
        const data = await calculateSubnet(cidrInput.value);
        setHidden(subnetPractice, true);
        renderSubnet(data);
    } catch (error) {
        showError(error.message);
    }
});

practiceBtn.addEventListener('click', async () => {
    try {
        const response = await fetch('/api/subnet/practice');
        const data = await response.json();
        if (!response.ok) {
            throw new Error(data.error || '无法生成练习题');
        }
        cidrInput.value = data.cidr;
        subnetPractice.textContent = data.question;
        setHidden(subnetPractice, false);
        renderSubnet(data.answer);
    } catch (error) {
        showError(error.message);
    }
});

routePracticeBtn?.addEventListener('click', async () => {
    try {
        const response = await fetch('/api/route/practice');
        const data = await response.json();
        if (!response.ok) {
            throw new Error(data.error || '无法生成路由练习题');
        }
        routePracticeQuestion.textContent = data.question;
        setHidden(routePracticeQuestion, false);
        routePracticeTable.innerHTML = data.routes.map((route) => {
            const isAnswer = route.prefix === data.answer.prefix;
            const matched = data.matches.some((item) => item.prefix === route.prefix);
            return `
                <div class="route-row ${isAnswer ? 'active' : ''}">
                    <span>${route.prefix} ${matched ? '· 匹配' : ''}</span>
                    <strong>${route.next_hop}${isAnswer ? ' · 最优' : ''}</strong>
                </div>
            `;
        }).join('');
        routePracticeExplain.textContent = data.explain;
    } catch (error) {
        routePracticeExplain.textContent = error.message;
    }
});

subnetForm.dispatchEvent(new Event('submit'));
routePracticeBtn?.click();
