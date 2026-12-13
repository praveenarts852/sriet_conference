(function(){const b=document.querySelector(".nav-toggle"),n=document.querySelector("nav");if(!b)return;
b.addEventListener("click",()=>{const o=n.classList.toggle("open");b.setAttribute("aria-expanded",o)});})();
