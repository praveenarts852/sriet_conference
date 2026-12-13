document.querySelectorAll(".has-dd>a").forEach(a=>{const li=a.parentElement;
a.addEventListener("click",e=>{if(innerWidth<=1120&&!li.classList.contains("open")){e.preventDefault();li.classList.add("open")}});
li.addEventListener("keydown",e=>{if(e.key==="Escape"){li.classList.remove("open");a.focus()}})});
document.addEventListener("click",e=>{if(!e.target.closest(".has-dd"))document.querySelectorAll(".has-dd.open").forEach(l=>l.classList.remove("open"))});
