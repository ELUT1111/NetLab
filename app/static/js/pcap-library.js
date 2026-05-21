document.querySelectorAll('.copy-pcap').forEach((button) => {
    button.addEventListener('click', async () => {
        const text = button.dataset.sample || '';
        try {
            await navigator.clipboard.writeText(text);
            button.textContent = '已复制';
        } catch {
            button.textContent = '复制失败';
        }
        window.setTimeout(() => {
            button.textContent = '复制到导入区';
        }, 1600);
    });
});
