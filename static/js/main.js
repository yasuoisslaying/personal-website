// Year in footer
const yearEl = document.getElementById("year");
if (yearEl) yearEl.textContent = new Date().getFullYear();

// Mobile nav toggle
const toggle = document.querySelector(".nav-toggle");
const links = document.querySelector(".nav-links");
if (toggle && links) {
    toggle.addEventListener("click", () => links.classList.toggle("open"));
    links.querySelectorAll("a").forEach((a) =>
        a.addEventListener("click", () => links.classList.remove("open")),
    );
}

// Shrink nav on scroll
const nav = document.querySelector(".nav");
let lastScroll = 0;
window.addEventListener("scroll", () => {
    const y = window.scrollY;
    if (nav) {
        nav.style.boxShadow = y > 20 ? "0 4px 18px rgba(0,0,0,0.4)" : "none";
    }
    lastScroll = y;
});

// Fade-in on scroll using IntersectionObserver
const observer = new IntersectionObserver(
    (entries) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add("visible");
                observer.unobserve(entry.target);
            }
        });
    },
    { threshold: 0.12 },
);

document
    .querySelectorAll(".section, .project, .card, .skill-group")
    .forEach((el) => {
        el.classList.add("fade-in");
        observer.observe(el);
    });

// Auto-scroll to #contact if a flash message is present
if (document.querySelector(".flash")) {
    const contact = document.getElementById("contact");
    if (contact) contact.scrollIntoView({ behavior: "smooth" });
}
