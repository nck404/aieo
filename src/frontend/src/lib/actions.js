export function reveal(node, options = {}) {
    const { threshold = 0.1, delay = 0 } = options;

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                setTimeout(() => {
                    node.classList.add('active');
                }, delay);
                // Unobserve if you only want it to happen once
                observer.unobserve(node);
            }
        });
    }, {
        threshold
    });

    node.classList.add('reveal');
    observer.observe(node);

    return {
        destroy() {
            observer.disconnect();
        }
    };
}
