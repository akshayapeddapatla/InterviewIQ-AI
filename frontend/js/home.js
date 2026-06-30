// ==========================================
// InterviewIQ-AI
// Home Page
// ==========================================

// Navbar Shadow on Scroll

const header = document.querySelector("header");

window.addEventListener("scroll", () => {

    if (window.scrollY > 50) {

        header.style.background = "rgba(7,11,29,.95)";
        header.style.boxShadow = "0 10px 25px rgba(0,0,0,.35)";

    }

    else {

        header.style.background = "rgba(7,11,29,.80)";
        header.style.boxShadow = "none";

    }

});

// Smooth Animation

const observer = new IntersectionObserver((entries) => {

    entries.forEach(entry => {

        if (entry.isIntersecting) {

            entry.target.classList.add("show");

        }

    });

}, {

    threshold: 0.15

});

document.querySelectorAll(

    ".feature-card,.step,.tech-card,.stat-card,.about"

).forEach(el => {

    observer.observe(el);

});

// Smooth Scroll

document.querySelectorAll('a[href^="#"]').forEach(anchor => {

    anchor.addEventListener("click", function (e) {

        e.preventDefault();

        document.querySelector(this.getAttribute("href"))
            .scrollIntoView({

                behavior: "smooth"

            });

    });

});