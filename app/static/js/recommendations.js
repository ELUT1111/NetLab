const ROADMAP_KEY = 'netlab_roadmap_completed';
const QUIZ_KEY = 'netlab_quiz_history';

const defaultRecommendations = [
    { title: '从学习路线开始', url: '/roadmap', reason: '按阶段建立完整知识链路' },
    { title: '做一次抓包实验', url: '/packet-lab', reason: '把协议概念落到报文证据' },
    { title: '练习子网划分', url: '/subnetting', reason: '网络层和路由题的基础能力' },
];

const categoryRoutes = [
    { keyword: '子网', title: '强化子网划分', url: '/subnetting' },
    { keyword: '路由', title: '复习路由算法', url: '/protocol/routing-algorithms' },
    { keyword: 'DNS', title: '复盘 DNS 解析', url: '/protocol/dns' },
    { keyword: 'TCP', title: '复盘 TCP', url: '/protocol/tcp' },
    { keyword: '性能', title: '定位网络性能问题', url: '/protocol/performance-troubleshooting' },
    { keyword: '安全', title: '复习网络安全', url: '/protocol/network-security' },
    { keyword: '抓包', title: '回到抓包实验', url: '/packet-lab' },
    { keyword: '排障', title: '做排障训练', url: '/troubleshooting' },
    { keyword: 'Web', title: '复习现代 Web 网络', url: '/protocol/modern-web-networking' },
];

function readJson(key) {
    try {
        return JSON.parse(localStorage.getItem(key)) || {};
    } catch {
        return {};
    }
}

function nextRoadmapRecommendation() {
    const progress = readJson(ROADMAP_KEY);
    const completed = Object.values(progress).filter(Boolean).length;
    if (completed >= 6) return null;
    return {
        title: completed ? '继续学习路线' : '开始学习路线',
        url: '/roadmap',
        reason: `当前完成 ${completed} 个阶段，继续推进下一阶段`,
    };
}

function weakQuizRecommendations() {
    const history = readJson(QUIZ_KEY);
    const stats = {};
    Object.entries(history).forEach(([key, record]) => {
        const category = key.split('::')[0] || '综合';
        stats[category] ??= { attempts: 0, wrong: 0 };
        stats[category].attempts += record.attempts || 0;
        stats[category].wrong += record.wrong || 0;
    });

    return Object.entries(stats)
        .filter(([, item]) => item.attempts > 0 && item.wrong > 0)
        .sort((a, b) => (b[1].wrong / b[1].attempts) - (a[1].wrong / a[1].attempts))
        .slice(0, 3)
        .map(([category, item]) => {
            const matched = categoryRoutes.find((route) => category.includes(route.keyword));
            return {
                title: matched?.title || `复习 ${category}`,
                url: matched?.url || '/quiz',
                reason: `${category} 错误 ${item.wrong}/${item.attempts}，建议先补概念再做题`,
            };
        });
}

function renderRecommendations() {
    const target = document.getElementById('adaptiveRecommendations');
    if (!target) return;

    const items = [];
    const next = nextRoadmapRecommendation();
    if (next) items.push(next);
    items.push(...weakQuizRecommendations());
    if (items.length < 3) {
        defaultRecommendations.forEach((item) => {
            if (!items.some((existing) => existing.url === item.url)) {
                items.push(item);
            }
        });
    }

    target.innerHTML = items.slice(0, 4).map((item) => `
        <a class="adaptive-card" href="${item.url}">
            <strong>${item.title}</strong>
            <span>${item.reason}</span>
        </a>
    `).join('');
}

renderRecommendations();
