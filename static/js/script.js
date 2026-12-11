/* ==========================================
   SafeRoad AI
   Premium JavaScript
========================================== */

// -----------------------------
// AOS Animation
// -----------------------------

AOS.init({
    duration:1000,
    once:true
});

// -----------------------------
// Counter Animation
// -----------------------------

const counters=document.querySelectorAll(".counter");

counters.forEach(counter=>{

const updateCounter=()=>{

const target=+counter.getAttribute("data-target");

const count=+counter.innerText;

const increment=target/150;

if(count<target){

counter.innerText=Math.ceil(count+increment);

setTimeout(updateCounter,20);

}
else{

counter.innerText=target;

}

};

updateCounter();

});

// -----------------------------
// Navbar Background on Scroll
// -----------------------------

window.addEventListener("scroll",()=>{

const navbar=document.querySelector(".navbar");

if(window.scrollY>60){

navbar.style.background="rgba(0,0,0,.85)";
navbar.style.padding="12px 0";

}
else{

navbar.style.background="rgba(0,0,0,.35)";
navbar.style.padding="18px 0";

}

});

// -----------------------------
// Active Navbar Link
// -----------------------------

const navLinks=document.querySelectorAll(".nav-link");

navLinks.forEach(link=>{

link.addEventListener("click",()=>{

navLinks.forEach(item=>item.classList.remove("active"));

link.classList.add("active");

});

});

// -----------------------------
// Button Hover Effect
// -----------------------------

const buttons=document.querySelectorAll(".btn");

buttons.forEach(button=>{

button.addEventListener("mouseenter",()=>{

button.style.transform="translateY(-5px)";

});

button.addEventListener("mouseleave",()=>{

button.style.transform="translateY(0px)";

});

});

// -----------------------------
// Fade Animation
// -----------------------------

const observer=new IntersectionObserver(entries=>{

entries.forEach(entry=>{

if(entry.isIntersecting){

entry.target.classList.add("fade-up");

}

});

});

document.querySelectorAll(".feature-card,.counter-box").forEach(el=>{

observer.observe(el);

});

// -----------------------------
// Hero Floating Effect
// -----------------------------

const heroImage=document.querySelector(".hero-image");

if(heroImage){

let position=0;

setInterval(()=>{

position+=0.02;

heroImage.style.transform=`translateY(${Math.sin(position)*10}px)`;

},20);

}

// -----------------------------
// Scroll Progress Bar
// -----------------------------

const progress=document.createElement("div");

progress.style.position="fixed";
progress.style.top="0";
progress.style.left="0";
progress.style.height="5px";
progress.style.background="#1d75ff";
progress.style.width="0%";
progress.style.zIndex="99999";

document.body.appendChild(progress);

window.addEventListener("scroll",()=>{

const scrollTop=document.documentElement.scrollTop;

const height=document.documentElement.scrollHeight-document.documentElement.clientHeight;

progress.style.width=(scrollTop/height)*100+"%";

});

// -----------------------------
// Back To Top Button
// -----------------------------

const topBtn=document.createElement("button");

topBtn.innerHTML='<i class="fas fa-arrow-up"></i>';

topBtn.style.position="fixed";
topBtn.style.bottom="25px";
topBtn.style.right="25px";
topBtn.style.width="55px";
topBtn.style.height="55px";
topBtn.style.borderRadius="50%";
topBtn.style.border="none";
topBtn.style.background="#1d75ff";
topBtn.style.color="white";
topBtn.style.fontSize="20px";
topBtn.style.cursor="pointer";
topBtn.style.display="none";
topBtn.style.zIndex="99999";
topBtn.style.boxShadow="0 8px 20px rgba(0,0,0,.3)";

document.body.appendChild(topBtn);

window.addEventListener("scroll",()=>{

if(window.scrollY>400){

topBtn.style.display="block";

}
else{

topBtn.style.display="none";

}

});

topBtn.addEventListener("click",()=>{

window.scrollTo({

top:0,

behavior:"smooth"

});

});

// -----------------------------
// Typing Effect
// -----------------------------

const heading=document.querySelector(".hero h1");

if(heading){

const text=heading.innerText;

heading.innerHTML="";

let i=0;

function typing(){

if(i<text.length){

heading.innerHTML+=text.charAt(i);

i++;

setTimeout(typing,35);

}

}

typing();

}

// -----------------------------
// Mouse Glow Effect
// -----------------------------

const glow=document.createElement("div");

glow.style.position="fixed";
glow.style.width="250px";
glow.style.height="250px";
glow.style.borderRadius="50%";
glow.style.pointerEvents="none";
glow.style.background="radial-gradient(circle, rgba(29,117,255,.25), transparent 70%)";
glow.style.transform="translate(-50%,-50%)";
glow.style.zIndex="-1";

document.body.appendChild(glow);

document.addEventListener("mousemove",(e)=>{

glow.style.left=e.clientX+"px";
glow.style.top=e.clientY+"px";

});

// -----------------------------
// Console Message
// -----------------------------

console.log("%cSafeRoad AI Loaded Successfully 🚦",
"color:#1d75ff;font-size:18px;font-weight:bold;");