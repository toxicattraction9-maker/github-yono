document.addEventListener('DOMContentLoaded', function() {
    const hamburger = document.querySelector('.hamburger');
    const nav = document.querySelector('.nav');
    const filterTabs = document.querySelectorAll('.filter-tab');
    const gameCards = document.querySelectorAll('.game-card');
    const downloadBtns = document.querySelectorAll('.download-btn');

    hamburger.addEventListener('click', function() {
        nav.classList.toggle('active');
        hamburger.classList.toggle('active');
    });

    function updateCardNumbers(filterValue) {
        let counter = 1;
        gameCards.forEach(card => {
            const category = card.getAttribute('data-category');
            const numberEl = card.querySelector('.game-number');
            
            if (filterValue === 'all') {
                if (category === 'all' || category === 'new') {
                    numberEl.textContent = counter + '.';
                    counter++;
                }
            } else if (filterValue === 'new') {
                if (category === 'new') {
                    numberEl.textContent = counter + '.';
                    counter++;
                }
            }
        });
    }

    filterTabs.forEach(tab => {
        tab.addEventListener('click', function() {
            filterTabs.forEach(t => t.classList.remove('active'));
            this.classList.add('active');

            const filterValue = this.getAttribute('data-filter');

            gameCards.forEach(card => {
                const category = card.getAttribute('data-category');
                
                if (filterValue === 'all') {
                    card.classList.remove('hidden');
                } else if (filterValue === 'new') {
                    if (category === 'new') {
                        card.classList.remove('hidden');
                    } else {
                        card.classList.add('hidden');
                    }
                }
            });

            updateCardNumbers(filterValue);

            if (window.innerWidth <= 768) {
                nav.classList.remove('active');
                hamburger.classList.remove('active');
            }
        });
    });

    downloadBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            const gameName = this.closest('.game-info').querySelector('.game-name').textContent;
            alert('Downloading ' + gameName + '...\nRedirecting to download page!');
        });
    });

    const navLinks = document.querySelectorAll('.nav-link');
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            if (href.startsWith('#') && href !== '#home') {
                e.preventDefault();
                const targetSection = document.querySelector(href);
                if (targetSection) {
                    window.scrollTo({
                        top: targetSection.offsetTop - 70,
                        behavior: 'smooth'
                    });
                }
            }
            
            if (window.innerWidth <= 768) {
                nav.classList.remove('active');
                hamburger.classList.remove('active');
            }
        });
    });

    window.addEventListener('scroll', function() {
        const header = document.querySelector('.header');
        if (window.scrollY > 50) {
            header.style.boxShadow = '0 2px 20px rgba(0, 0, 0, 0.5)';
        } else {
            header.style.boxShadow = 'none';
        }
    });

    updateCardNumbers('all');
});
