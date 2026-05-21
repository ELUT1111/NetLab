// Shared layer card toggle logic for osi.html and tcpip.html
function toggleLayer(card) {
    const wasExpanded = card.classList.contains('expanded');
    document.querySelectorAll('.layer-card').forEach(c => c.classList.remove('expanded'));
    if (!wasExpanded) {
        card.classList.add('expanded');
        setTimeout(() => {
            card.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        }, 100);
    }
}

// Auto-expand if hash present in URL
window.addEventListener('DOMContentLoaded', () => {
    const hash = window.location.hash;
    if (hash) {
        const card = document.querySelector(hash);
        if (card) {
            setTimeout(() => {
                card.classList.add('expanded');
                card.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }, 300);
        }
    }
});
