const sourceSelect = document.getElementById('routeSource');
const targetSelect = document.getElementById('routeTarget');
const runButton = document.getElementById('runDijkstra');
const graphEl = document.getElementById('routingGraph');
const stepsEl = document.getElementById('routingSteps');

const positions = {
    A: { x: 12, y: 28 },
    B: { x: 32, y: 18 },
    C: { x: 34, y: 66 },
    D: { x: 58, y: 28 },
    E: { x: 62, y: 68 },
    F: { x: 86, y: 48 },
};

function initSelectors() {
    const options = ROUTING_DATA.nodes.map((node) => `<option value="${node}">${node}</option>`).join('');
    sourceSelect.innerHTML = options;
    targetSelect.innerHTML = options;
    sourceSelect.value = 'A';
    targetSelect.value = 'F';
}

function neighborsOf(node) {
    return ROUTING_DATA.edges
        .filter((edge) => edge.source === node || edge.target === node)
        .map((edge) => ({
            node: edge.source === node ? edge.target : edge.source,
            cost: edge.cost,
        }));
}

function runDijkstra(source, target) {
    const distances = Object.fromEntries(ROUTING_DATA.nodes.map((node) => [node, Infinity]));
    const previous = {};
    const visited = new Set();
    const snapshots = [];
    distances[source] = 0;

    while (visited.size < ROUTING_DATA.nodes.length) {
        const current = ROUTING_DATA.nodes
            .filter((node) => !visited.has(node))
            .sort((a, b) => distances[a] - distances[b])[0];
        if (!current || distances[current] === Infinity) break;

        visited.add(current);
        snapshots.push({
            current,
            distances: { ...distances },
            visited: [...visited],
        });
        if (current === target) break;

        neighborsOf(current).forEach((neighbor) => {
            if (visited.has(neighbor.node)) return;
            const candidate = distances[current] + neighbor.cost;
            if (candidate < distances[neighbor.node]) {
                distances[neighbor.node] = candidate;
                previous[neighbor.node] = current;
            }
        });
    }

    const path = [];
    let cursor = target;
    while (cursor) {
        path.unshift(cursor);
        if (cursor === source) break;
        cursor = previous[cursor];
    }

    return {
        cost: distances[target],
        path: path[0] === source ? path : [],
        snapshots,
    };
}

function renderGraph(path = []) {
    const pathEdges = new Set();
    for (let index = 0; index < path.length - 1; index++) {
        pathEdges.add([path[index], path[index + 1]].sort().join('-'));
    }

    graphEl.innerHTML = `
        ${ROUTING_DATA.edges.map((edge) => {
            const a = positions[edge.source];
            const b = positions[edge.target];
            const dx = b.x - a.x;
            const dy = b.y - a.y;
            const length = Math.hypot(dx, dy);
            const angle = Math.atan2(dy, dx) * 180 / Math.PI;
            const active = pathEdges.has([edge.source, edge.target].sort().join('-')) ? 'active' : '';
            return `
                <div class="routing-edge ${active}" style="left:${a.x}%;top:${a.y}%;width:${length}%;transform:rotate(${angle}deg);">
                    <span>${edge.cost}</span>
                </div>
            `;
        }).join('')}
        ${ROUTING_DATA.nodes.map((node) => `
            <div class="routing-node ${path.includes(node) ? 'active' : ''}" style="left:${positions[node].x}%;top:${positions[node].y}%;">
                ${node}
            </div>
        `).join('')}
    `;
}

function renderSteps(result) {
    if (!result.path.length) {
        stepsEl.innerHTML = '<div class="diagnosis-row"><strong>不可达</strong><span>结果</span><p>源与目标之间没有可用路径。</p></div>';
        return;
    }

    const snapshotRows = result.snapshots.map((snapshot, index) => {
        const distanceText = Object.entries(snapshot.distances)
            .map(([node, distance]) => `${node}:${distance === Infinity ? '∞' : distance}`)
            .join(' · ');
        return `
            <div class="diagnosis-row">
                <strong>第 ${index + 1} 轮</strong>
                <span>选中 ${snapshot.current}</span>
                <p>已确认：${snapshot.visited.join(', ')}；距离表：${distanceText}</p>
            </div>
        `;
    }).join('');

    stepsEl.innerHTML = `
        <div class="diagnosis-row">
            <strong>最短路径</strong>
            <span>Cost ${result.cost}</span>
            <p>${result.path.join(' → ')}</p>
        </div>
        ${snapshotRows}
    `;
}

function simulate() {
    const result = runDijkstra(sourceSelect.value, targetSelect.value);
    renderGraph(result.path);
    renderSteps(result);
}

initSelectors();
runButton.addEventListener('click', simulate);
sourceSelect.addEventListener('change', simulate);
targetSelect.addEventListener('change', simulate);
simulate();
