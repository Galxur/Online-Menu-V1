// First script - Show/hide registration element on scroll
(function() {
  const regis = document.getElementById("regis");

  function handleRegistrationScroll() {
    if (window.scrollY > 20) {
      regis.style.bottom = "0"; // Show at the bottom
    } else {
      regis.style.bottom = "-100px"; // Hide below
    }
  }

  window.addEventListener('scroll', handleRegistrationScroll);
})();

// Second script - Navbar smooth scrolling and highlighting
(function() {
  document.addEventListener('DOMContentLoaded', function() {
    const navbar = document.querySelector('.scrollmenu');
    const navLinks = document.querySelectorAll('.nav-link');
    const sections = document.querySelectorAll('section');

    // Smooth scroll to section when clicking navbar links
    navLinks.forEach(link => {
      link.addEventListener('click', function(e) {
        e.preventDefault();
        const targetId = this.getAttribute('href');
        const targetSection = document.querySelector(targetId);

        // Calculate position accounting for navbar height
        const targetPosition = targetSection.offsetTop - navbar.offsetHeight;

        // Smooth scroll using native browser behavior
        window.scrollTo({
          top: targetPosition,
          behavior: 'smooth'
        });
      });
    });

    // Highlight current section in navbar while scrolling
    function highlightActiveSection() {
      const scrollPosition = window.scrollY + navbar.offsetHeight;

      sections.forEach(section => {
        const sectionTop = section.offsetTop;
        const sectionHeight = section.offsetHeight;

        if (scrollPosition >= sectionTop &&
          scrollPosition < sectionTop + sectionHeight) {
          const id = section.getAttribute('id');
          navLinks.forEach(link => {
            link.classList.toggle('active',
              link.getAttribute('href') === `#${id}`);
          });
        }
      });
    }

    window.addEventListener('scroll', highlightActiveSection);
    highlightActiveSection(); // Run once on load
  });
})();