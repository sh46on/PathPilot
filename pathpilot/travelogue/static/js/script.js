document.addEventListener('DOMContentLoaded', function() {
    // Hero Slider
    const slides = document.querySelectorAll('.slide');
    const dots = document.querySelectorAll('.dot');
    const prevBtn = document.querySelector('.prev');
    const nextBtn = document.querySelector('.next');
    let currentSlide = 0;
    const slideInterval = 5000; // 5 seconds
    let slideTimer;

    // Initialize slider
    function initSlider() {
        slides[currentSlide].classList.add('active');
        dots[currentSlide].classList.add('active');
        startSlideTimer();
    }

    // Show slide
    function showSlide(n) {
        // Reset all slides and dots
        slides.forEach(slide => slide.classList.remove('active'));
        dots.forEach(dot => dot.classList.remove('active'));

        // Calculate current slide index
        currentSlide = (n + slides.length) % slides.length;

        // Show current slide and dot
        slides[currentSlide].classList.add('active');
        dots[currentSlide].classList.add('active');
    }

    // Next slide
    function nextSlide() {
        showSlide(currentSlide + 1);
        resetSlideTimer();
    }

    // Previous slide
    function prevSlide() {
        showSlide(currentSlide - 1);
        resetSlideTimer();
    }

    // Start slide timer
    function startSlideTimer() {
        slideTimer = setInterval(nextSlide, slideInterval);
    }

    // Reset slide timer
    function resetSlideTimer() {
        clearInterval(slideTimer);
        startSlideTimer();
    }

    // Dot click event
    dots.forEach((dot, index) => {
        dot.addEventListener('click', () => {
            showSlide(index);
            resetSlideTimer();
        });
    });

    // Navigation buttons
    nextBtn.addEventListener('click', nextSlide);
    prevBtn.addEventListener('click', prevSlide);

    // Initialize slider
    initSlider();

    // Mobile menu toggle (for future responsive implementation)
    const mobileMenuToggle = document.createElement('div');
    mobileMenuToggle.className = 'mobile-menu-toggle';
    mobileMenuToggle.innerHTML = '<i class="fas fa-bars"></i>';
    document.querySelector('header .container').appendChild(mobileMenuToggle);

    mobileMenuToggle.addEventListener('click', function() {
        document.querySelector('nav').classList.toggle('active');
    });

    // Video card click event
    const videoCards = document.querySelectorAll('.video-card');
    videoCards.forEach(card => {
        card.addEventListener('click', function() {
            // In a real implementation, this would open a modal or redirect to video page
            alert('Video playback would start here in a full implementation');
        });
    });



    // Experience card click event
    const experienceCards = document.querySelectorAll('.experience-card');
    experienceCards.forEach(card => {
        card.addEventListener('click', function() {
            // In a real implementation, this would redirect to the experience page
            alert('Redirecting to experience details page');
        });
    });

    // Destination card click event
    const destinationCards = document.querySelectorAll('.destination-card');
    destinationCards.forEach(card => {
        card.addEventListener('click', function() {
            // In a real implementation, this would redirect to the destination page

        });
    });
});