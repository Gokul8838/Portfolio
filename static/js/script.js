// =============================
// Sticky Navbar
// =============================

window.addEventListener("scroll", function () {

    const navbar = document.querySelector("header");

    if (window.scrollY > 50) {

        navbar.style.boxShadow = "0 10px 25px rgba(0,0,0,0.1)";
        navbar.style.background = "#ffffff";

    }

    else {

        navbar.style.boxShadow = "none";
        navbar.style.background = "#ffffff";

    }

});


// =============================
// Smooth Scroll
// =============================

document.querySelectorAll('a[href^="#"]').forEach(anchor => {

    anchor.addEventListener("click", function (e) {

        e.preventDefault();

        const target = document.querySelector(this.getAttribute("href"));

        if(target){

            target.scrollIntoView({

                behavior: "smooth"

            });

        }

    });

});


// =============================
// Active Navigation
// =============================

const navLinks = document.querySelectorAll(".nav-links a");

navLinks.forEach(link => {

    if(link.href === window.location.href){

        link.classList.add("active");

    }

});


// =============================
// Scroll Animation
// =============================

const cards = document.querySelectorAll(

".project-card,.skill-category,.certificate-card,.stat-card,.explore-card"

);

const observer = new IntersectionObserver(entries => {

    entries.forEach(entry => {

        if(entry.isIntersecting){

            entry.target.classList.add("show");

        }

    });

},{

    threshold:0.15

});

cards.forEach(card=>{

    card.classList.add("hidden");

    observer.observe(card);

});


// =============================
// Button Hover Effect
// =============================

const buttons = document.querySelectorAll(".btn");

buttons.forEach(btn=>{

    btn.addEventListener("mouseenter",()=>{

        btn.style.transform="translateY(-4px)";

    });

    btn.addEventListener("mouseleave",()=>{

        btn.style.transform="translateY(0px)";

    });

});


// =============================
// Contact Form Validation
// =============================

const form=document.querySelector("form");

if(form){

form.addEventListener("submit",function(e){

const inputs=form.querySelectorAll("input, textarea");

let valid=true;

inputs.forEach(input=>{

if(input.value.trim()===""){

valid=false;

input.style.border="2px solid red";

}

else{

input.style.border="1px solid #ddd";

}

});

if(!valid){

e.preventDefault();

alert("Please fill all fields.");

}

});

}


// =============================
// Typing Effect
// =============================

const heading=document.querySelector(".hero-content h3");

if(heading){

const text=heading.innerText;

heading.innerHTML="";

let i=0;

function typing(){

if(i<text.length){

heading.innerHTML+=text.charAt(i);

i++;

setTimeout(typing,70);

}

}

typing();

}