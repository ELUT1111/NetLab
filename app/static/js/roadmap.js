const ROADMAP_STORAGE_KEY = 'netlab_roadmap_completed';

const roadmapChecks = Array.from(document.querySelectorAll('.roadmap-check'));
const roadmapProgressFill = document.getElementById('roadmapProgressFill');
const roadmapProgressText = document.getElementById('roadmapProgressText');
const roadmapNextStep = document.getElementById('roadmapNextStep');

function loadRoadmapProgress() {
    try {
        return JSON.parse(localStorage.getItem(ROADMAP_STORAGE_KEY)) || {};
    } catch {
        return {};
    }
}

function saveRoadmapProgress(progress) {
    localStorage.setItem(ROADMAP_STORAGE_KEY, JSON.stringify(progress));
}

function renderRoadmapProgress() {
    const progress = loadRoadmapProgress();
    let completed = 0;
    let nextTitle = '';

    roadmapChecks.forEach((check) => {
        const done = Boolean(progress[check.dataset.stage]);
        check.checked = done;
        check.closest('.roadmap-stage')?.classList.toggle('completed', done);
        if (done) completed++;
        if (!done && !nextTitle) {
            nextTitle = check.closest('.study-panel-head')?.querySelector('.stage-check span')?.textContent || '';
        }
    });

    const total = roadmapChecks.length;
    const percent = total ? Math.round((completed / total) * 100) : 0;
    roadmapProgressFill.style.width = `${percent}%`;
    roadmapProgressText.textContent = `已完成 ${completed} / ${total} 个阶段`;
    roadmapNextStep.textContent = nextTitle ? `下一步：${nextTitle}` : '全部阶段已完成';
}

roadmapChecks.forEach((check) => {
    check.addEventListener('change', () => {
        const progress = loadRoadmapProgress();
        progress[check.dataset.stage] = check.checked;
        saveRoadmapProgress(progress);
        renderRoadmapProgress();
    });
});

renderRoadmapProgress();
