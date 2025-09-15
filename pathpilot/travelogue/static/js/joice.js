document.addEventListener('DOMContentLoaded', function() {
    // Initialize the map
    const map = L.map('location-map').setView([18.2208, -66.5901], 15);

    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
    }).addTo(map);

    // Add a marker for the resort location
    const resortMarker = L.marker([18.2208, -66.5901]).addTo(map)
        .bindPopup('<b>Paradise Resort</b><br>123 Oceanview Drive');

    // Get directions button
    document.getElementById('get-directions').addEventListener('click', function() {
        window.open('https://www.google.com/maps/dir//18.2208,-66.5901', '_blank');
    });

    // Image gallery functionality
    const galleryItems = document.querySelectorAll('.gallery-item img');
    const modal = document.getElementById('image-modal');
    const modalImg = document.getElementById('modal-image');
    const captionText = document.getElementById('caption');

    galleryItems.forEach(item => {
        item.addEventListener('click', function() {
            modal.style.display = 'block';
            modalImg.src = this.src;
            captionText.innerHTML = this.nextElementSibling.innerHTML;
        });
    });

    // Close modal
    document.querySelector('.close').addEventListener('click', function() {
        modal.style.display = 'none';
    });

    // Close modal when clicking outside the image
    modal.addEventListener('click', function(e) {
        if (e.target === modal) {
            modal.style.display = 'none';
        }
    });

    // Image upload functionality
    const uploadBtn = document.getElementById('upload-btn');
    const imageUpload = document.getElementById('image-upload');

    uploadBtn.addEventListener('click', function() {
        imageUpload.click();
    });

    imageUpload.addEventListener('change', function(e) {
        const file = e.target.files[0];
        if (file) {
            const reader = new FileReader();

            reader.onload = function(event) {
                const gallery = document.getElementById('image-gallery');
                const newItem = document.createElement('div');
                newItem.className = 'gallery-item';

                const img = document.createElement('img');
                img.src = event.target.result;
                img.alt = 'Uploaded image';

                const desc = document.createElement('div');
                desc.className = 'img-desc';
                desc.textContent = 'New uploaded image';

                newItem.appendChild(img);
                newItem.appendChild(desc);
                gallery.appendChild(newItem);

                // Add click event to the new image
                img.addEventListener('click', function() {
                    modal.style.display = 'block';
                    modalImg.src = this.src;
                    captionText.innerHTML = this.nextElementSibling.innerHTML;
                });
            };

            reader.readAsDataURL(file);
        }
    });

    // Contact form submission
    const contactForm = document.getElementById('contact-form');

    contactForm.addEventListener('submit', function(e) {
        e.preventDefault();

        const name = document.getElementById('name').value;
        const email = document.getElementById('email').value;
        const message = document.getElementById('message').value;

        // Here you would typically send the data to a server
        console.log('Form submitted:', { name, email, message });

        alert('Thank you for your message! We will get back to you soon.');
        contactForm.reset();
    });
});