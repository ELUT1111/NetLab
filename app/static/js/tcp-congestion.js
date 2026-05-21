const scenarioSelect = document.getElementById('congestionScenario');
const rttSelect = document.getElementById('congestionRtt');
const runCongestionButton = document.getElementById('runCongestion');
const chartEl = document.getElementById('congestionChart');
const summaryEl = document.getElementById('congestionSummary');
const stepsEl = document.getElementById('congestionSteps');

function initCongestionControls() {
    scenarioSelect.innerHTML = CONGESTION_SCENARIOS.map((scenario) => (
        `<option value="${scenario.id}">${scenario.title}</option>`
    )).join('');
}

function simulateCongestion(scenario) {
    let cwnd = scenario.initial_cwnd;
    let ssthresh = scenario.ssthresh;
    const rows = [];

    for (let round = 1; round <= scenario.rounds; round++) {
        let phase = cwnd < ssthresh ? '慢启动' : '拥塞避免';
        let event = '正常 ACK';

        if (scenario.loss_rounds.includes(round)) {
            event = '丢包';
            ssthresh = Math.max(2, Math.floor(cwnd / 2));
            cwnd = Math.max(1, ssthresh);
            phase = '恢复';
        } else if (scenario.ecn_rounds.includes(round)) {
            event = 'ECN 标记';
            ssthresh = Math.max(2, Math.floor(cwnd * 0.75));
            cwnd = ssthresh;
            phase = '提前降速';
        } else {
            cwnd = phase === '慢启动' ? cwnd * 2 : cwnd + 1;
        }

        rows.push({ round, cwnd, ssthresh, phase, event });
    }

    return rows;
}

function renderCongestion() {
    const scenario = CONGESTION_SCENARIOS.find((item) => item.id === scenarioSelect.value) || CONGESTION_SCENARIOS[0];
    const rtt = Number(rttSelect.value);
    const rows = simulateCongestion(scenario);
    const maxCwnd = Math.max(...rows.map((row) => row.cwnd), 1);

    chartEl.innerHTML = rows.map((row) => `
        <div class="congestion-bar ${row.event !== '正常 ACK' ? 'event' : ''}" style="height:${Math.max(8, row.cwnd / maxCwnd * 100)}%;">
            <span>${row.cwnd}</span>
        </div>
    `).join('');

    const final = rows[rows.length - 1];
    const roughThroughput = Math.round((final.cwnd * 1460 * 8) / (rtt / 1000) / 1000);
    summaryEl.innerHTML = `
        <div class="route-row">
            <span>${scenario.title}</span>
            <strong>最终 cwnd ${final.cwnd} MSS</strong>
        </div>
        <div class="route-row">
            <span>粗略吞吐估算</span>
            <strong>${roughThroughput} Kbps</strong>
        </div>
        <div class="packet-insight">${scenario.note}</div>
    `;

    stepsEl.innerHTML = rows.map((row) => `
        <div class="diagnosis-row">
            <strong>RTT ${row.round}</strong>
            <span>${row.phase}</span>
            <p>cwnd=${row.cwnd} MSS，ssthresh=${row.ssthresh}，事件：${row.event}</p>
        </div>
    `).join('');
}

initCongestionControls();
runCongestionButton.addEventListener('click', renderCongestion);
scenarioSelect.addEventListener('change', renderCongestion);
rttSelect.addEventListener('change', renderCongestion);
renderCongestion();
