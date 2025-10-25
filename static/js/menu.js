

document.addEventListener('DOMContentLoaded', function() {
    // Code for toggling product descriptions
    const descriptionToggles = document.querySelectorAll('.description-btn');

    descriptionToggles.forEach(toggle => {
        toggle.addEventListener('click', function() {
            const content = this.nextElementSibling;
            const icon = this.querySelector('.description-icon');

            this.classList.toggle('active');

            if (content.style.display === "none") {
                content.style.display = "block";
                // Change to "up" icon when expanded
                icon.src = "{% static 'images/up.png' %}";
                setTimeout(() => {
                    content.classList.toggle('active');
                }, 50);
            } else {
                content.style.display = "none";
                // Change back to "down" icon when collapsed
                icon.src = "{% static 'images/down.png' %}";
            }
        });
    });

    function openTab(evt, tabName) {
        document.querySelectorAll('.navbar').forEach(tab => {
            tab.classList.remove('active');
        });
        document.querySelectorAll('.navbar').forEach(btn => {
            btn.classList.remove('active');
        });
        document.getElementById(tabName).classList.add('active');

        evt.currentTarget.classList.add('active');
    }
    window.openTab = openTab;





});