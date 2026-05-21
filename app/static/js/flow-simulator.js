// FLOW_STEPS is set by the template before this script loads:
//   <script>const FLOW_STEPS = {{ steps | safe }};</script>
//   <script src="/static/js/flow-simulator.js"></script>

let isRunning = false;
let ws = null;
let activeFlowSteps = FLOW_STEPS;

function getSelectedMode() {
    const selected = document.querySelector('input[name="flowMode"]:checked');
    return selected ? selected.value : 'osi';
}

function getStepsForMode(mode) {
    return mode === 'real' ? REAL_FLOW_STEPS : FLOW_STEPS;
}

function startFlow() {
    if (isRunning) return;
    isRunning = true;

    const message = document.getElementById('messageInput').value || 'Hello, Network!';
    const mode = getSelectedMode();
    activeFlowSteps = getStepsForMode(mode);
    const btn = document.getElementById('btnStart');
    btn.disabled = true;
    btn.textContent = '⏳ 模拟中...';

    // Reset timeline
    const timeline = document.getElementById('flowTimeline');
    timeline.innerHTML = '';

    // Build all steps first (hidden)
    activeFlowSteps.forEach((step, i) => {
        const div = createStepElement(step, i);
        timeline.appendChild(div);
    });

    // Connect WebSocket
    const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
    ws = new WebSocket(`${protocol}//${window.location.host}/ws/flow`);

    ws.onopen = () => {
        ws.send(JSON.stringify({ action: 'start', message: message, mode: mode }));
    };

    ws.onmessage = (event) => {
        const data = JSON.parse(event.data);

        if (data.type === 'flow_step') {
            showStep(data.current - 1, data.progress);
        } else if (data.type === 'flow_complete') {
            completeFlow(data.message);
        }
    };

    ws.onerror = () => {
        // Fallback: run locally
        runLocalSimulation(message);
    };
}

function runLocalSimulation(message) {
    let i = 0;
    const total = activeFlowSteps.length;

    function nextStep() {
        if (i >= total) {
            completeFlow(`数据 "${message}" 已成功从发送端传输到接收端！`);
            return;
        }
        showStep(i, Math.round(((i + 1) / total) * 100));
        i++;
        setTimeout(nextStep, 2000);
    }

    nextStep();
}

function showStep(index, progress) {
    const steps = document.querySelectorAll('.flow-step');
    if (!steps[index]) return;

    // Mark previous as completed
    for (let i = 0; i < index; i++) {
        steps[i].classList.remove('active');
        steps[i].classList.add('completed');
    }

    // Mark current as active
    steps[index].classList.add('active');
    steps[index].scrollIntoView({ behavior: 'smooth', block: 'nearest' });

    // Update progress
    document.getElementById('progressFill').style.width = progress + '%';
    document.getElementById('progressText').textContent = `步骤 ${index + 1} / ${activeFlowSteps.length} — ${progress}%`;

    // Update packet visualization
    updatePacketVisual(index);
}

function updatePacketVisual(index) {
    const step = activeFlowSteps[index];
    const data = document.getElementById('pktData');
    const tcp = document.getElementById('pktTcp');
    const ip = document.getElementById('pktIp');
    const eth = document.getElementById('pktEth');
    const box = document.getElementById('packetBox');

    // Sender side: accumulate layers
    if (step.side === 'sender') {
        if (step.layer >= 7) data.style.display = '';
        if (step.layer === 4) { tcp.style.display = ''; data.style.display = ''; }
        if (step.layer === 3) { tcp.style.display = ''; ip.style.display = ''; data.style.display = ''; }
        if (step.layer <= 2) { tcp.style.display = ''; ip.style.display = ''; eth.style.display = ''; data.style.display = ''; }
        if (step.layer === 1) { box.classList.add('animating'); }
    }
    // Network: all visible
    else if (step.side === 'network') {
        data.style.display = '';
        tcp.style.display = '';
        ip.style.display = '';
        eth.style.display = '';
        box.classList.add('animating');
    }
    // Receiver side: strip layers
    else {
        if (step.layer === 1) { box.classList.remove('animating'); eth.style.display = ''; ip.style.display = ''; tcp.style.display = ''; data.style.display = ''; }
        if (step.layer === 2) { eth.style.display = 'none'; }
        if (step.layer === 3) { ip.style.display = 'none'; }
        if (step.layer === 4) { tcp.style.display = 'none'; }
        if (step.layer >= 5) { data.style.display = ''; tcp.style.display = 'none'; ip.style.display = 'none'; eth.style.display = 'none'; }
        if (step.layer === 7) { data.style.display = ''; }
    }
}

function createStepElement(step, index) {
    const div = document.createElement('div');
    div.className = 'flow-step';

    const sideClass = step.side;
    const sideLabel = step.side === 'sender' ? '发送端' : step.side === 'network' ? '网络' : '接收端';
    const badgeClass = step.side === 'sender' ? 'encapsulate' : step.side === 'network' ? 'transmit' : 'de-encapsulate';
    const badgeText = step.side === 'sender' ? '封装 ▲' : step.side === 'network' ? '传输 ↔' : '解封装 ▼';

    div.innerHTML = `
        <div class="flow-step-header">
            <div class="flow-step-icon ${sideClass}">${step.side === 'sender' ? '📤' : step.side === 'network' ? '🌐' : '📥'}</div>
            <div>
                <div class="flow-step-title">${step.action}</div>
                <div class="flow-step-layer">${sideLabel} · ${step.layer_name}</div>
            </div>
            <span class="flow-step-badge ${badgeClass}">${badgeText}</span>
        </div>
        <div class="flow-step-body">
            <p>${step.description}</p>
            <div class="flow-step-pdu">
                <span>${step.pdu_before}</span>
                <span class="arrow">→</span>
                <span style="font-weight: 600;">${step.pdu_after}</span>
            </div>
            ${step.header_added !== '无' ? `<div class="flow-step-header-added">📦 添加: ${step.header_added}</div>` : ''}
            <div class="flow-step-detail">${step.detail}</div>
        </div>
    `;

    return div;
}

function completeFlow(message) {
    isRunning = false;

    // Mark all steps as completed
    document.querySelectorAll('.flow-step').forEach(s => {
        s.classList.remove('active');
        s.classList.add('completed');
    });

    document.getElementById('progressFill').style.width = '100%';
    document.getElementById('progressText').textContent = '✅ 传输完成！';

    const btn = document.getElementById('btnStart');
    btn.disabled = false;
    btn.textContent = '🚀 重新模拟';

    // Add completion message
    const timeline = document.getElementById('flowTimeline');
    const complete = document.createElement('div');
    complete.className = 'card animate-in';
    complete.style.textAlign = 'center';
    complete.style.padding = '2rem';
    complete.innerHTML = `
        <div style="font-size: 3rem; margin-bottom: 1rem;">✅</div>
        <h3 style="color: var(--accent-green); margin-bottom: 0.5rem;">传输完成！</h3>
        <p style="color: var(--text-secondary);">${message}</p>
        <p style="color: var(--text-muted); font-size: 0.85rem; margin-top: 0.5rem;">
            数据按所选视角完成封装、传输与解封装过程
        </p>
    `;
    timeline.appendChild(complete);
    complete.scrollIntoView({ behavior: 'smooth', block: 'center' });

    if (ws) {
        ws.close();
        ws = null;
    }
}

function resetFlow() {
    if (ws) {
        ws.close();
        ws = null;
    }
    isRunning = false;

    document.getElementById('btnStart').disabled = false;
    document.getElementById('btnStart').textContent = '🚀 开始模拟';
    document.getElementById('progressFill').style.width = '0%';
    document.getElementById('progressText').textContent = '准备就绪';

    // Reset packet
    ['pktData', 'pktTcp', 'pktIp', 'pktEth'].forEach(id => {
        document.getElementById(id).style.display = 'none';
    });
    document.getElementById('packetBox').classList.remove('animating');

    // Reset timeline
    document.getElementById('flowTimeline').innerHTML = `
        <div style="text-align: center; color: var(--text-muted); padding: 3rem;">
            <div style="font-size: 3rem; margin-bottom: 1rem;">📡</div>
            <p>输入消息并点击"开始模拟"，<br>观看数据在网络中的完整旅程</p>
        </div>
    `;
}
