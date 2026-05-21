document.querySelectorAll('.lab-tab').forEach((tab) => {
    tab.addEventListener('click', () => {
        const scenario = tab.dataset.scenario;
        document.querySelectorAll('.lab-tab').forEach((item) => {
            item.classList.toggle('active', item.dataset.scenario === scenario);
        });
        document.querySelectorAll('.lab-panel').forEach((panel) => {
            panel.classList.toggle('active', panel.dataset.panel === scenario);
        });
    });
});

function textOf(element, selector) {
    return element.querySelector(selector)?.textContent.trim() || '';
}

function listTexts(element, selector) {
    return Array.from(element.querySelectorAll(selector))
        .map((item) => item.textContent.trim())
        .filter(Boolean);
}

function renderReport(button) {
    const panel = button.closest('.lab-panel');
    if (!panel) return;

    const title = textOf(panel, 'h2');
    const subtitle = textOf(panel, '.lab-panel-head p');
    const filters = listTexts(panel, '.filter-chips code');
    const packets = Array.from(panel.querySelectorAll('.packet-row'));
    const diagnosis = Array.from(panel.querySelectorAll('.diagnosis-row'));
    const reportBox = panel.querySelector('.report-box');

    const lines = [
        `实验主题：${title}`,
        `实验目标/症状：${subtitle}`,
        `生成时间：${new Date().toLocaleString('zh-CN')}`,
    ];

    if (filters.length) {
        lines.push(`建议过滤器：${filters.join('，')}`);
    }

    if (packets.length) {
        lines.push('关键报文：');
        packets.slice(0, 8).forEach((packet, index) => {
            const protocol = textOf(packet, '.packet-meta strong');
            const summary = textOf(packet, '.packet-body h3');
            const endpoint = textOf(packet, '.packet-body p');
            const insight = textOf(packet, '.packet-insight');
            lines.push(`${index + 1}. ${protocol}：${summary}；${endpoint}；观察点：${insight}`);
        });
    }

    if (diagnosis.length) {
        lines.push('分层诊断：');
        diagnosis.forEach((row, index) => {
            const layer = textOf(row, 'strong');
            const status = textOf(row, 'span');
            const evidence = textOf(row, 'p');
            lines.push(`${index + 1}. ${layer}：${status}；证据：${evidence}`);
        });
    }

    const rootCause = textOf(panel, '.packet-insight');
    if (rootCause && !packets.length) {
        lines.push(rootCause);
    }

    lines.push('复盘结论：先确认低层可达性，再向 DNS、传输层、TLS/HTTP 逐层收敛证据。');

    if (reportBox) {
        const reportText = lines.join('\n');
        reportBox.dataset.reportText = reportText;
        reportBox.innerHTML = `
            <div class="report-toolbar">
                <button class="btn btn-secondary save-report" type="button">保存报告</button>
                <button class="btn btn-secondary download-report" type="button">下载 Markdown</button>
            </div>
            <pre>${escapeHtml(reportText)}</pre>
        `;
        reportBox.classList.add('show');
        reportBox.querySelector('.save-report')?.addEventListener('click', () => saveReport(title, reportText));
        reportBox.querySelector('.download-report')?.addEventListener('click', () => downloadReport(title, reportText));
    }
}

function loadSavedReports() {
    try {
        return JSON.parse(localStorage.getItem('netlab_saved_reports')) || [];
    } catch {
        return [];
    }
}

function saveReport(title, text) {
    const reports = loadSavedReports();
    reports.unshift({
        title,
        text,
        createdAt: new Date().toISOString(),
    });
    localStorage.setItem('netlab_saved_reports', JSON.stringify(reports.slice(0, 30)));
    alert('报告已保存到本机浏览器。');
}

function downloadReport(title, text) {
    const content = `# ${title}\n\n${text}\n`;
    const blob = new Blob([content], { type: 'text/markdown;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `${title.replace(/[\\/:*?"<>|]/g, '-')}.md`;
    document.body.appendChild(link);
    link.click();
    link.remove();
    URL.revokeObjectURL(url);
}

function escapeHtml(value) {
    return value
        .replaceAll('&', '&amp;')
        .replaceAll('<', '&lt;')
        .replaceAll('>', '&gt;')
        .replaceAll('"', '&quot;')
        .replaceAll("'", '&#39;');
}

function inferProtocol(line) {
    const upper = line.toUpperCase();
    const candidates = ['DNS', 'ARP', 'ICMP', 'DHCP', 'TLS', 'HTTP', 'HTTPS', 'QUIC', 'UDP', 'TCP'];
    return candidates.find((item) => upper.includes(item)) || 'UNKNOWN';
}

function inferLayer(protocol) {
    if (['ARP'].includes(protocol)) return '链路层';
    if (['ICMP'].includes(protocol)) return '网络层';
    if (['TCP', 'UDP', 'QUIC'].includes(protocol)) return '传输层';
    if (['DNS', 'TLS', 'HTTP', 'HTTPS', 'DHCP'].includes(protocol)) return '应用层';
    return '待判断';
}

function extractEndpoint(line) {
    const match = line.match(/(\d{1,3}(?:\.\d{1,3}){3}(?:\.\d+)?)\s*[>→-]+\s*(\d{1,3}(?:\.\d{1,3}){3}(?:\.\d+)?)/);
    if (!match) return '未识别端点';
    return `${match[1]} → ${match[2]}`;
}

function parsePacketImport() {
    const input = document.getElementById('packetImportInput');
    const output = document.getElementById('packetImportResult');
    if (!input || !output) return;

    const lines = input.value.split('\n').map((line) => line.trim()).filter(Boolean);
    if (!lines.length) {
        output.innerHTML = '<div class="subnet-error">请先粘贴至少一行抓包文本。</div>';
        return;
    }

    const rows = lines.slice(0, 40).map((line, index) => {
        const protocol = inferProtocol(line);
        return {
            index: index + 1,
            protocol,
            layer: inferLayer(protocol),
            endpoint: extractEndpoint(line),
            summary: line.length > 140 ? `${line.slice(0, 140)}...` : line,
        };
    });

    const counts = rows.reduce((acc, row) => {
        acc[row.protocol] = (acc[row.protocol] || 0) + 1;
        return acc;
    }, {});

    output.innerHTML = `
        <div class="route-row">
            <span>已解析 ${rows.length} 行</span>
            <strong>${Object.entries(counts).map(([key, value]) => `${key}:${value}`).join(' · ')}</strong>
        </div>
        <div class="packet-list">
            ${rows.map((row) => `
                <div class="packet-row compact">
                    <div class="packet-meta">
                        <span>#${row.index}</span>
                        <strong>${row.protocol}</strong>
                        <em>${row.layer}</em>
                    </div>
                    <div class="packet-body">
                        <h3>${escapeHtml(row.endpoint)}</h3>
                        <p>${escapeHtml(row.summary)}</p>
                    </div>
                </div>
            `).join('')}
        </div>
    `;
}

document.querySelectorAll('.generate-report').forEach((button) => {
    button.addEventListener('click', () => renderReport(button));
});

document.getElementById('parsePacketImport')?.addEventListener('click', parsePacketImport);
