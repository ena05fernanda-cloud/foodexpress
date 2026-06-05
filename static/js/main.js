document.addEventListener('DOMContentLoaded', () => {
    // Auto-close messages/alerts after 4 seconds
    const alerts = document.querySelectorAll('.alert-dismissible');
    alerts.forEach(alert => {
        setTimeout(() => {
            const closeButton = alert.querySelector('.btn-close');
            if (closeButton) {
                // Smooth fade out using Bootstrap's alert class methods
                const bsAlert = new bootstrap.Alert(alert);
                bsAlert.close();
            }
        }, 4000);
    });

    // Helper for visual cart count badge animation
    window.animateCartBadge = () => {
        const badge = document.getElementById('cart-count');
        if (badge) {
            badge.classList.add('position-relative');
            badge.style.transform = 'scale(1.4)';
            badge.style.transition = 'transform 0.2s ease';
            setTimeout(() => {
                badge.style.transform = 'scale(1.0)';
            }, 200);
        }
    };
});
