// Show/hide registration element on scroll
(function() {
  const regis = document.getElementById("regis");

  function handleRegistrationScroll() {
    if (window.scrollY > 20) {
      regis.style.bottom = "0";
    } else {
      regis.style.bottom = "-100px";
    }
  }

  window.addEventListener('scroll', handleRegistrationScroll);
})();

// Navbar smooth scrolling and highlighting
(function() {
  document.addEventListener('DOMContentLoaded', function() {
    const navbar = document.querySelector('.scrollmenu');
    const navLinks = document.querySelectorAll('.nav-link');
    const sections = document.querySelectorAll('section');

    navLinks.forEach(link => {
      link.addEventListener('click', function(e) {
        e.preventDefault();
        const targetId = this.getAttribute('href');
        const targetSection = document.querySelector(targetId);

        const targetPosition = targetSection.offsetTop - navbar.offsetHeight;

        window.scrollTo({
          top: targetPosition,
          behavior: 'smooth'
        });
      });
    });

    function highlightActiveSection() {
      const scrollPosition = window.scrollY + navbar.offsetHeight;

      sections.forEach(section => {
        const sectionTop = section.offsetTop;
        const sectionHeight = section.offsetHeight;

        if (scrollPosition >= sectionTop && scrollPosition < sectionTop + sectionHeight) {
          const id = section.getAttribute('id');
          navLinks.forEach(link => {
            link.classList.toggle('active', link.getAttribute('href') === `#${id}`);
          });
        }
      });
    }

    window.addEventListener('scroll', highlightActiveSection);
    highlightActiveSection();
  });
})();

// Toggle quantity input and second add button
function toggleInputs(button) {
  const form = button.closest('form');
  form.querySelector('.num-input').style.display = 'flex';
  form.querySelector('.add-to-cart-2').style.display = 'inline-block';
  button.style.display = 'none';
}

// Toggle product descriptions
document.addEventListener('DOMContentLoaded', function() {
    const descriptionToggles = document.querySelectorAll('.description-btn');

    descriptionToggles.forEach(toggle => {
        toggle.addEventListener('click', function() {
            const content = this.nextElementSibling;

            // Toggle the expanded class
            content.classList.toggle('expanded');

            // Toggle the active class on the button
            this.classList.toggle('active');

            // Change the icon/text if needed
            const textElement = this.querySelector('.description-text');
            if (content.classList.contains('expanded')) {
                textElement.textContent = textElement.textContent.replace('▽', '△');
            } else {
                textElement.textContent = textElement.textContent.replace('△', '▽');
            }
        });
    });
});

document.addEventListener('DOMContentLoaded', function() {
    const toggleButtons = document.querySelectorAll('.toggle-additional-btn');

    toggleButtons.forEach(button => {
        button.addEventListener('click', function() {
            const mainRow = this.closest('.main-row');
            const additionalRows = mainRow.parentNode.querySelectorAll('.additional-row');

            additionalRows.forEach(row => {
                if (row.style.display === 'none') {
                    row.style.display = 'table-row';
                    this.textContent = 'کمتر△';
                } else {
                    row.style.display = 'none';
                    this.textContent = 'بیشتر▽';
                }
            });
        });
    });
});

// Button-triggered Card Popup

const triggerButton = document.getElementById('triggerButton');
        const popupCard = document.getElementById('popupCard');
       const contentSection = document.getElementById('contentSection');

        triggerButton.addEventListener('click', function() {
            // Show the card
            popupCard.style.display = 'block';

            // Dim the page
            contentSection.style.opacity = '0.2';

        });

        function closeCard() {
            // Hide the card
            popupCard.style.display = 'none';

            // Restore page opacity
            contentSection.style.opacity = '1';
        }

        // Close card when clicking outside of it
        window.addEventListener('click', function(event) {
            if (event.target === contentSection  && popupCard.style.display === 'block') {
                closeCard();
            }
        });

                // Close card with Escape key
        document.addEventListener('keydown', function(event) {
            if (event.key === 'Escape' && popupCard.classList.contains('active')) {
                closeCard();
            }
        });

//  Loading page
  window.addEventListener('load', function () {
            document.getElementById('loadingspinner').style.display = 'none';
            document.getElementById('contentSection').style.display = 'block';
        });