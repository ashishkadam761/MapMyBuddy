/* BURGER MENU */

const burger = document.getElementById("burger");
const nav = document.getElementById("navMenu");

burger.addEventListener("click", () => {

nav.classList.toggle("active");

});


/* HERO SLIDESHOW */

let slides = document.querySelectorAll(".slide");

let index = 0;

function showSlide(){

slides[index].classList.remove("active");

index = (index + 1) % slides.length;

slides[index].classList.add("active");

}

setInterval(showSlide,6000);

/* PLACES CAROUSEL */

const container = document.querySelector(".carousel-container");
const track = document.querySelector(".carousel-track");
const prevBtn = document.querySelector(".carousel-btn.prev");
const nextBtn = document.querySelector(".carousel-btn.next");

function getScrollAmount() {
    const card = document.querySelector(".place-card");
    return card.offsetWidth + 25; // card width + gap
}

nextBtn.addEventListener("click", () => {
    container.scrollBy({
        left: getScrollAmount(),
        behavior: "smooth"
    });
});

prevBtn.addEventListener("click", () => {
    container.scrollBy({
        left: -getScrollAmount(),
        behavior: "smooth"
    });
});
/* MOBILE PHONE SLIDESHOW */

const phoneSlides = document.querySelectorAll(".mobile-slideshow img");

let phoneIndex = 0;

function showPhoneSlide(){

phoneSlides[phoneIndex].classList.remove("active");

phoneIndex = (phoneIndex + 1) % phoneSlides.length;

phoneSlides[phoneIndex].classList.add("active");

}

phoneSlides[0].classList.add("active");

setInterval(showPhoneSlide,3500);

/* ---chat-----------------------------------------------------------------*/

window.onload = function() {
    let box = document.querySelector(".messages");
    if (box) {
        box.scrollTop = box.scrollHeight;
    }
};