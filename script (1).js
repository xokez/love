let currentPage = 1;

function goToPage(pageNum) {
    // Ocultar página actual
    const currentPageElement = document.querySelector('.page.active');
    currentPageElement.classList.remove('active');
    
    setTimeout(() => {
        currentPageElement.classList.add('hidden');
        
        // Mostrar nueva página
        let nextPage;
        if (pageNum === 5) {
            nextPage = document.getElementById('page5');
        } else {
            nextPage = document.getElementById('page' + pageNum);
        }
        
        nextPage.classList.remove('hidden');
        setTimeout(() => {
            nextPage.classList.add('active');
            
            // Iniciar animación de corazones en página 2
            if (pageNum === 2) {
                createHearts();
            }
        }, 50);
    }, 300);
    
    currentPage = pageNum;
}

function showResponse(response) {
    const currentPageElement = document.querySelector('.page.active');
    currentPageElement.classList.remove('active');
    
    setTimeout(() => {
        currentPageElement.classList.add('hidden');
        
        let responsePage;
        if (response === 'yes') {
            responsePage = document.getElementById('pageResponseYes');
        } else {
            responsePage = document.getElementById('pageResponseNo');
        }
        
        responsePage.classList.remove('hidden');
        setTimeout(() => {
            responsePage.classList.add('active');
        }, 50);
    }, 300);
}

function createHearts() {
    const container = document.getElementById('heartsContainer');
    const heartCount = 12;
    
    for (let i = 0; i < heartCount; i++) {
        setTimeout(() => {
            const heart = document.createElement('div');
            heart.className = 'heart';
            heart.textContent = '♥';
            heart.style.left = Math.random() * 100 + '%';
            heart.style.animationDelay = Math.random() * 2 + 's';
            heart.style.animationDuration = (4 + Math.random() * 3) + 's';
            container.appendChild(heart);
            
            // Eliminar el corazón después de la animación
            setTimeout(() => {
                heart.remove();
            }, 8000);
        }, i * 400);
    }
}

// Prevenir scroll horizontal en móvil
document.addEventListener('touchmove', function(e) {
    if (e.touches.length > 1) {
        e.preventDefault();
    }
}, { passive: false });
