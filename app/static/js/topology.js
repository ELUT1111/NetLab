const sourceSelect = document.getElementById('sourceNode');
const targetSelect = document.getElementById('targetNode');
const simulateBtn = document.getElementById('simulatePath');
const pathSummary = document.getElementById('pathSummary');
const pathSteps = document.getElementById('pathSteps');
const topologyCanvas = document.getElementById('topologyCanvas');
const topologyReport = document.getElementById('topologyReport');
const generateTopologyReportBtn = document.getElementById('generateTopologyReport');
let lastTopologyData = null;

function positionTopologyLinks() {
    const canvasRect = topologyCanvas.getBoundingClientRect();
    document.querySelectorAll('.topology-link').forEach((link) => {
        const source = document.querySelector(`[data-node="${link.dataset.source}"]`);
        const target = document.querySelector(`[data-node="${link.dataset.target}"]`);
        if (!source || !target) return;

        const sourceRect = source.getBoundingClientRect();
        const targetRect = target.getBoundingClientRect();
        const x1 = sourceRect.left + sourceRect.width / 2 - canvasRect.left;
        const y1 = sourceRect.top + sourceRect.height / 2 - canvasRect.top;
        const x2 = targetRect.left + targetRect.width / 2 - canvasRect.left;
        const y2 = targetRect.top + targetRect.height / 2 - canvasRect.top;
        const length = Math.hypot(x2 - x1, y2 - y1);
        const angle = Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI;

        link.style.left = `${x1}px`;
        link.style.top = `${y1}px`;
        link.style.width = `${length}px`;
        link.style.transform = `rotate(${angle}deg)`;
    });
}

function clearTopologyState() {
    document.querySelectorAll('.topology-node').forEach((node) => node.classList.remove('active', 'endpoint'));
    document.querySelectorAll('.topology-link').forEach((link) => link.classList.remove('active'));
}

function markPath(path) {
    clearTopologyState();
    path.forEach((nodeId) => {
        const node = document.querySelector(`[data-node="${nodeId}"]`);
        if (node) node.classList.add('active');
    });
    [path[0], path[path.length - 1]].forEach((nodeId) => {
        const node = document.querySelector(`[data-node="${nodeId}"]`);
        if (node) node.classList.add('endpoint');
    });
    for (let index = 0; index < path.length - 1; index++) {
        const a = path[index];
        const b = path[index + 1];
        document.querySelectorAll('.topology-link').forEach((link) => {
            const matchesForward = link.dataset.source === a && link.dataset.target === b;
            const matchesBackward = link.dataset.source === b && link.dataset.target === a;
            if (matchesForward || matchesBackward) link.classList.add('active');
        });
    }
}

function renderPath(data) {
    lastTopologyData = data;
    markPath(data.path);
    pathSummary.innerHTML = `
        <div class="route-row">
            <span>${data.source.label} → ${data.target.label}</span>
            <strong>${data.same_subnet ? '同网段交换' : '跨网段路由'}</strong>
        </div>
        <div class="route-row">
            <span>路径</span>
            <strong>${data.path.join(' → ')}</strong>
        </div>
    `;
    pathSteps.innerHTML = data.steps.map((step) => `
        <div class="diagnosis-row">
            <strong>${step.title}</strong>
            <span>Step</span>
            <p>${step.detail}</p>
        </div>
    `).join('') + renderForwardingTables(data.tables);
    if (topologyReport) {
        topologyReport.classList.remove('show');
        topologyReport.innerHTML = '';
    }
}

function renderForwardingTables(tables) {
    if (!tables) return '';
    const arpRows = (tables.arp || []).map((row) => `<li>${row.ip} → ${row.mac}（${row.note}）</li>`).join('');
    const macRows = (tables.mac || []).map((row) => `<li>${row.switch}: ${row.mac} → ${row.port}</li>`).join('');
    const routeRows = (tables.routes || []).map((row) => `<li>${row.prefix} → ${row.next_hop} · ${row.out}</li>`).join('');
    return `
        <div class="forwarding-tables">
            <div><strong>ARP 表</strong><ul>${arpRows}</ul></div>
            <div><strong>MAC 表</strong><ul>${macRows}</ul></div>
            <div><strong>路由表</strong><ul>${routeRows}</ul></div>
        </div>
    `;
}

async function simulatePath() {
    const url = `/api/topology/path?source=${encodeURIComponent(sourceSelect.value)}&target=${encodeURIComponent(targetSelect.value)}`;
    const response = await fetch(url);
    const data = await response.json();
    if (response.ok) {
        renderPath(data);
    }
}

function escapeHtml(value) {
    return value
        .replaceAll('&', '&amp;')
        .replaceAll('<', '&lt;')
        .replaceAll('>', '&gt;')
        .replaceAll('"', '&quot;')
        .replaceAll("'", '&#39;');
}

function generateTopologyReport() {
    if (!lastTopologyData || !topologyReport) return;
    const data = lastTopologyData;
    const lines = [
        `实验主题：拓扑路径模拟`,
        `源节点：${data.source.label}（${data.source.ip || data.source.id}）`,
        `目标节点：${data.target.label}（${data.target.ip || data.target.id}）`,
        `通信类型：${data.same_subnet ? '同网段交换' : '跨网段路由'}`,
        `转发路径：${data.path.join(' → ')}`,
        `生成时间：${new Date().toLocaleString('zh-CN')}`,
        '关键步骤：',
        ...data.steps.map((step, index) => `${index + 1}. ${step.title}：${step.detail}`),
    ];

    if (data.tables?.arp?.length) {
        lines.push('ARP 表观察：');
        data.tables.arp.forEach((row) => lines.push(`- ${row.ip} → ${row.mac}：${row.note}`));
    }
    if (data.tables?.mac?.length) {
        lines.push('MAC 表观察：');
        data.tables.mac.forEach((row) => lines.push(`- ${row.switch}: ${row.mac} → ${row.port}`));
    }
    if (data.tables?.routes?.length) {
        lines.push('路由表观察：');
        data.tables.routes.forEach((row) => lines.push(`- ${row.prefix} → ${row.next_hop} · ${row.out}`));
    }

    lines.push('复盘结论：同网段重点看 ARP 与交换表，跨网段重点看默认网关、下一跳和最长前缀匹配。');
    const reportText = lines.join('\n');
    topologyReport.innerHTML = `
        <div class="report-toolbar">
            <button class="btn btn-secondary" id="saveTopologyReport" type="button">保存报告</button>
            <button class="btn btn-secondary" id="downloadTopologyReport" type="button">下载 Markdown</button>
        </div>
        <pre>${escapeHtml(reportText)}</pre>
    `;
    topologyReport.classList.add('show');
    document.getElementById('saveTopologyReport')?.addEventListener('click', () => saveTopologyReport('拓扑路径模拟', reportText));
    document.getElementById('downloadTopologyReport')?.addEventListener('click', () => downloadTopologyReport('拓扑路径模拟', reportText));
}

function loadTopologyReports() {
    try {
        return JSON.parse(localStorage.getItem('netlab_saved_reports')) || [];
    } catch {
        return [];
    }
}

function saveTopologyReport(title, text) {
    const reports = loadTopologyReports();
    reports.unshift({ title, text, createdAt: new Date().toISOString() });
    localStorage.setItem('netlab_saved_reports', JSON.stringify(reports.slice(0, 30)));
    alert('报告已保存到本机浏览器。');
}

function downloadTopologyReport(title, text) {
    const blob = new Blob([`# ${title}\n\n${text}\n`], { type: 'text/markdown;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `${title}.md`;
    document.body.appendChild(link);
    link.click();
    link.remove();
    URL.revokeObjectURL(url);
}

simulateBtn.addEventListener('click', simulatePath);
generateTopologyReportBtn?.addEventListener('click', generateTopologyReport);
document.querySelectorAll('.scenario-pill').forEach((pill) => {
    pill.addEventListener('click', () => {
        sourceSelect.value = pill.dataset.source;
        targetSelect.value = pill.dataset.target;
        document.querySelectorAll('.scenario-pill').forEach((item) => item.classList.remove('active'));
        pill.classList.add('active');
        simulatePath();
    });
});
window.addEventListener('resize', positionTopologyLinks);
positionTopologyLinks();
simulatePath();
