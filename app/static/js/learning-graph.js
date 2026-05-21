function renderLearningNode(nodeId) {
    const node = LEARNING_GRAPH.nodes.find((item) => item.id === nodeId);
    const prereqs = LEARNING_GRAPH.edges.filter((edge) => edge.to === nodeId);
    const next = LEARNING_GRAPH.edges.filter((edge) => edge.from === nodeId);

    document.querySelectorAll('.protocol-node').forEach((item) => {
        item.classList.toggle('active', item.dataset.node === nodeId);
    });
    document.querySelectorAll('.edge-list .route-row').forEach((item) => {
        item.classList.toggle('active', item.dataset.from === nodeId || item.dataset.to === nodeId);
    });

    const prereqHtml = prereqs.length
        ? prereqs.map((edge) => `<code>${edge.from} → ${nodeId}：${edge.label}</code>`).join('')
        : '<code>无强前置，适合作为起点</code>';
    const nextHtml = next.length
        ? next.map((edge) => `<code>${nodeId} → ${edge.to}：${edge.label}</code>`).join('')
        : '<code>可进入综合排障与复盘</code>';

    document.getElementById('graphDetail').innerHTML = `
        <div class="graph-node-detail">
            <h3>${node.label} · ${node.group}</h3>
            <p>${node.note}</p>
            <h4>前置概念</h4>
            <div class="command-list">${prereqHtml}</div>
            <h4>后续方向</h4>
            <div class="command-list">${nextHtml}</div>
        </div>
    `;
}

document.querySelectorAll('.protocol-node').forEach((node) => {
    node.addEventListener('click', () => renderLearningNode(node.dataset.node));
});

renderLearningNode(LEARNING_GRAPH.nodes[0].id);
