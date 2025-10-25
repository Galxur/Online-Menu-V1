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
  const numInput = form.querySelector('.num-input');
  const addToCart2 = form.querySelector('.add-to-cart-2');
  const additionalOption = form.querySelector('.additional-option');
  const additionalPrice = form.querySelector('.additional-price');

  // Always show these if they exist
  if (numInput) numInput.style.display = 'block';
  if (addToCart2) addToCart2.style.display = 'inline-block';

  // Only try to show these if they exist
  if (additionalOption) additionalOption.style.display = 'block';
  if (additionalPrice) additionalPrice.style.display = 'inline';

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