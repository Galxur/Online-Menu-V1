document.addEventListener('DOMContentLoaded', function() {
    // Get all menu sections and nav items
    const menuSections = document.querySelectorAll('.menu');
    const navItems = document.querySelectorAll('.nav-item');
    const navbar = document.getElementById('navbar');
    const searchInput = document.getElementById('searchInput');
    const cards = document.querySelectorAll('.card');

    // Store original content for highlighting
    const originalContents = new Map();
    cards.forEach(card => {
        originalContents.set(card, {
            title: card.querySelector('h3').innerHTML,
            description: card.querySelector('p').innerHTML
        });
    });

    // Function to scroll navbar to make active item visible
    function scrollNavbarToActiveItem(activeItem) {
        const navbarRect = navbar.getBoundingClientRect();
        const itemRect = activeItem.getBoundingClientRect();

        // Check if the item is not fully visible
        if (itemRect.left < navbarRect.left || itemRect.right > navbarRect.right) {
            // Calculate scroll position to center the active item
            const scrollLeft = activeItem.offsetLeft - (navbar.offsetWidth / 2) + (activeItem.offsetWidth / 2);

            // Smooth scroll to the calculated position
            navbar.scrollTo({
                left: scrollLeft,
                behavior: 'smooth'
            });
        }
    }

    // Function to update active section
    function setActiveSection(sectionId) {
        // Remove active class from all sections and nav items
        menuSections.forEach(section => {
            section.classList.remove('active');
        });

        navItems.forEach(item => {
            item.classList.remove('active');
        });

        // Add active class to the current section and corresponding nav item
        const activeSection = document.getElementById(sectionId);
        if (activeSection) {
            activeSection.classList.add('active');
        }

        const activeNavItem = document.querySelector(`.nav-item[data-target="${sectionId}"]`);
        if (activeNavItem) {
            activeNavItem.classList.add('active');
            // Scroll navbar to make active item visible
            scrollNavbarToActiveItem(activeNavItem);
        }
    }

    // Function to highlight search terms in text
    function highlightText(text, searchTerm) {
        if (!searchTerm) return text;

        const regex = new RegExp(`(${searchTerm})`, 'gi');
        return text.replace(regex, '<span class="highlight">$1</span>');
    }

    // Function to perform search
    function performSearch() {
        const searchTerm = searchInput.value.trim().toLowerCase();
        let hasResults = false;

        // Reset all cards to original content first
        cards.forEach(card => {
            const original = originalContents.get(card);
            if (original) {
                card.querySelector('h3').innerHTML = original.title;
                card.querySelector('p').innerHTML = original.description;
            }
            card.style.display = 'block';
        });

        // Show all sections initially
        menuSections.forEach(section => {
            section.style.display = 'block';
        });

        // If search is empty, show all items
        if (!searchTerm) {
            // Remove any existing no results message
            const existingNoResults = document.querySelector('.no-results');
            if (existingNoResults) {
                existingNoResults.remove();
            }

            // Reset active section based on scroll
            updateActiveSectionOnScroll();
            return;
        }

        // Filter cards based on search term
        cards.forEach(card => {
            const title = card.querySelector('h3').textContent.toLowerCase();
            const description = card.querySelector('p').textContent.toLowerCase();

            if (title.includes(searchTerm) || description.includes(searchTerm)) {
                hasResults = true;

                // Highlight matching text
                card.querySelector('h3').innerHTML = highlightText(card.querySelector('h3').textContent, searchTerm);
                card.querySelector('p').innerHTML = highlightText(card.querySelector('p').textContent, searchTerm);
            } else {
                card.style.display = 'none';
            }
        });

        // Hide empty sections and show sections with results
        menuSections.forEach(section => {
            const sectionCards = section.querySelectorAll('.card');
            let hasVisibleCards = false;

            sectionCards.forEach(card => {
                if (card.style.display !== 'none') {
                    hasVisibleCards = true;
                }
            });

            if (hasVisibleCards) {
                section.style.display = 'block';
            } else {
                section.style.display = 'none';
            }
        });

        // Show no results message if needed
        const existingNoResults = document.querySelector('.no-results');
        if (existingNoResults) {
            existingNoResults.remove();
        }

        if (!hasResults) {
            const noResults = document.createElement('div');
            noResults.className = 'no-results';
            noResults.textContent = `نتیجه‌ای برای "${searchTerm}" یافت نشد`;
            document.body.appendChild(noResults);
        } else {
            // If we have results, update active section to first visible one
            const firstVisibleSection = Array.from(menuSections).find(section =>
                section.style.display !== 'none'
            );

            if (firstVisibleSection) {
                setActiveSection(firstVisibleSection.id);

                // Scroll to the first visible section
                firstVisibleSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        }
    }

    // Function to update active section based on scroll
    function updateActiveSectionOnScroll() {
        let currentSectionId = '';

        menuSections.forEach(section => {
            if (section.style.display === 'none') return;

            const sectionTop = section.offsetTop - 100;
            const sectionHeight = section.offsetHeight;

            if (window.scrollY >= sectionTop &&
                window.scrollY < sectionTop + sectionHeight) {
                currentSectionId = section.id;
            }
        });

        if (currentSectionId) {
            setActiveSection(currentSectionId);
        }
    }

    // Add event listeners
    searchInput.addEventListener('input', performSearch);

    // Add hover event listeners to menu sections
    menuSections.forEach(section => {
        section.addEventListener('mouseenter', function() {
            if (searchInput.value.trim() === '') {
                setActiveSection(this.id);
            }
        });
    });

    // Add click event listeners to nav items for navigation
    navItems.forEach(item => {
        item.addEventListener('click', function() {
            const targetId = this.getAttribute('data-target');
            setActiveSection(targetId);

            // Scroll to the section
            const targetSection = document.getElementById(targetId);
            if (targetSection) {
                const offsetPosition = targetSection.offsetTop - 120;

                window.scrollTo({
                    top: offsetPosition,
                    behavior: 'smooth'
                });
            }
        });
    });

    // Update active section based on scroll position
    window.addEventListener('scroll', updateActiveSectionOnScroll);

    // Initial call to set active section
    updateActiveSectionOnScroll();
});

/* When the user clicks on the button,
toggle between hiding and showing the dropdown content */
// Dropdown functionality
function myFunctionCategory() {
    document.getElementById("CategoryDropdown").classList.toggle("show");
}

// Close the dropdown if the user clicks outside of it
window.onclick = function(event) {
    if (!event.target.matches('.dropbtn')) {
        var dropdowns = document.getElementsByClassName("dropdown-content");
        var i;
        for (i = 0; i < dropdowns.length; i++) {
            var openDropdown = dropdowns[i];
            if (openDropdown.classList.contains('show')) {
                openDropdown.classList.remove('show');
            }
        }
    }
}

// Add click event listeners to dropdown items
document.addEventListener('DOMContentLoaded', function() {
    const dropdownItems = document.querySelectorAll('.dropdown-content a');

    dropdownItems.forEach(item => {
        item.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('data-target');
            setActiveSection(targetId);

            // Scroll to the section with 200px offset
            const targetSection = document.getElementById(targetId);
            if (targetSection) {
                const offsetPosition = targetSection.offsetTop - 200;
                window.scrollTo({
                    top: offsetPosition,
                    behavior: 'smooth'
                });
            }

            // Close dropdown after selection
            document.getElementById("CategoryDropdown").classList.remove("show");
        });
    });
});

// Get all open buttons and close buttons
const openButtons = document.querySelectorAll('.popup-open-btn');
const closeButtons = document.querySelectorAll('.popup-close-btn');
const openButtons2 = document.querySelectorAll('.popup-filter');
const closeButtons2 = document.querySelectorAll('.popup-close-btn-filter');

// Add click event to each open button
openButtons.forEach(button => {
    button.addEventListener('click', () => {
        const popupId = button.getAttribute('data-popup');
        const popup = document.getElementById(popupId);
        if (popup) {
            popup.style.display = 'flex';
        }
    });
});

openButtons2.forEach(button => {
    button.addEventListener('click', () => {
        const popupId = button.getAttribute('data-popup');
        const popup = document.getElementById(popupId);
        if (popup) {
            popup.style.display = 'flex';
        }
    });
});

// Add click event to each close button
closeButtons.forEach(button => {
    button.addEventListener('click', () => {
        const popup = button.closest('.popup');
        if (popup) {
            popup.style.display = 'none';
        }
    });
});

closeButtons2.forEach(button => {
    button.addEventListener('click', () => {
        const popup = button.closest('.popup');
        if (popup) {
            popup.style.display = 'none';
        }
    });
});


// Close popup when clicking outside the content
window.addEventListener('click', (event) => {
    if (event.target.classList.contains('popup')) {
        event.target.style.display = 'none';
    }
});


// Dropdown functionality
function myFunctionFilter() {
    document.getElementById("FilterDropdown").classList.toggle("show");
}

// Close the dropdown if the user clicks outside of it
window.onclick = function(event) {
    if (!event.target.matches('.dropbtn')) {
        var dropdowns = document.getElementsByClassName("dropdown-content");
        var i;
        for (i = 0; i < dropdowns.length; i++) {
            var openDropdown = dropdowns[i];
            if (openDropdown.classList.contains('show')) {
                openDropdown.classList.remove('show');
            }
        }
    }
}

// Add click event listeners to dropdown items
document.addEventListener('DOMContentLoaded', function() {
    const dropdownItems = document.querySelectorAll('.dropdown-content a');

    dropdownItems.forEach(item => {
        item.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('data-target');
            setActiveSection(targetId);

            // Scroll to the section with 200px offset
            const targetSection = document.getElementById(targetId);
            if (targetSection) {
                const offsetPosition = targetSection.offsetTop - 200;
                window.scrollTo({
                    top: offsetPosition,
                    behavior: 'smooth'
                });
            }

            // Close dropdown after selection
            document.getElementById("FilterDropdown").classList.remove("show");
        });
    });
});

// فیلتر کردن بخش‌ها
function filterSelection(c) {
    var sections = document.getElementsByClassName("menu");

    if (c == "all") {
        // نمایش همه بخش‌ها
        for (var i = 0; i < sections.length; i++) {
            sections[i].classList.add("show");
        }
    } else {
        // مخفی کردن همه بخش‌ها
        for (var i = 0; i < sections.length; i++) {
            sections[i].classList.remove("show");
        }

        // نمایش بخش انتخاب شده
        var selectedSection = document.getElementById(c);
        if (selectedSection) {
            selectedSection.classList.add("show");
        }
    }

    // به‌روزرسانی دکمه‌های فعال
    var btnContainer = document.getElementById("myBtnContainer");
    var btns = btnContainer.getElementsByClassName("btn");
    for (var i = 0; i < btns.length; i++) {
        btns[i].classList.remove("active");
    }

    // پیدا کردن دکمه مربوطه و فعال کردن آن
    var activeBtn = Array.from(btns).find(btn =>
        btn.getAttribute('onclick') &&
        btn.getAttribute('onclick').includes("'" + c + "'")
    );

    if (activeBtn) {
        activeBtn.classList.add("active");
    }

    // بستن پاپ‌آپ فیلتر
    closeFilterPopup();
}

// مدیریت پاپ‌آپ فیلتر
document.querySelector('.popup-filter').addEventListener('click', function() {
    document.getElementById('popup21').style.display = 'flex';
});

function closeFilterPopup() {
    document.getElementById('popup21').style.display = 'none';
}

// مدیریت پاپ‌آپ‌های محصولات
document.querySelectorAll('.popup-open-btn').forEach(button => {
    button.addEventListener('click', function() {
        const popupId = this.getAttribute('data-popup');
        document.getElementById(popupId).style.display = 'flex';
    });
});

function closePopup(popupId) {
    document.getElementById(popupId).style.display = 'none';
}

// بستن پاپ‌آپ با کلیک خارج از آن
window.addEventListener('click', function(event) {
    if (event.target.classList.contains('popup')) {
        event.target.style.display = 'none';
    }
});

// مقداردهی اولیه - نمایش همه آیتم‌ها
filterSelection('all');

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