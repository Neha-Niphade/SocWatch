document.addEventListener('DOMContentLoaded', () => {
    const toggles = Array.from(document.querySelectorAll('.theme-toggle'));
    const currentTheme = localStorage.getItem('theme');
    const isDark = currentTheme === 'dark';

    if (isDark) {
        document.body.classList.add('dark');
    }

    const updateButtons = () => {
        toggles.forEach((button) => {
            button.textContent = document.body.classList.contains('dark') ? '☀️' : '🌙';
        });
    };

    updateButtons();

    toggles.forEach((button) => {
        button.addEventListener('click', (event) => {
            event.preventDefault();
            const nowDark = document.body.classList.toggle('dark');
            localStorage.setItem('theme', nowDark ? 'dark' : 'light');
            updateButtons();
        });
    });

    console.log('theme.js loaded, current theme:', document.body.classList.contains('dark') ? 'dark' : 'light');
});
