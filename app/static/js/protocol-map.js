function renderProtocolDetail(nodeId) {
    const node = PROTOCOL_GRAPH.nodes.find((item) => item.id === nodeId);
    const related = PROTOCOL_GRAPH.edges.filter((edge) => edge.from === nodeId || edge.to === nodeId);
    document.querySelectorAll('.protocol-node').forEach((item) => {
        item.classList.toggle('active', item.dataset.node === nodeId);
    });
    document.querySelectorAll('.edge-list .route-row').forEach((item) => {
        item.classList.toggle('active', item.dataset.from === nodeId || item.dataset.to === nodeId);
    });
    document.getElementById('graphDetail').innerHTML = `
        <div class="graph-node-detail">
            <h3>${node.label} · ${node.group}</h3>
            <p>${node.note}</p>
            <div class="command-list">
                ${related.map((edge) => `<code>${edge.from.toUpperCase()} → ${edge.to.toUpperCase()}：${edge.label}</code>`).join('')}
            </div>
        </div>
    `;
}

document.querySelectorAll('.protocol-node').forEach((node) => {
    node.addEventListener('click', () => renderProtocolDetail(node.dataset.node));
});

renderProtocolDetail(PROTOCOL_GRAPH.nodes[0].id);
