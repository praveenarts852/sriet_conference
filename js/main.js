const CONFIG={start:"2027-02-19T09:00:00"}; // edit conference start
(function(){const t=document.getElementById("count");if(t){const tick=()=>{let d=new Date(CONFIG.start)-new Date();
if(d<=0){t.textContent="The conference is under way or has concluded.";return}
const v=[["Days",864e5],["Hours",36e5],["Minutes",6e4]].map(([n,m])=>{const x=Math.floor(d/m);d-=x*m;return `<div><b>${x}</b><span>${n}</span></div>`});t.innerHTML=v.join("")};tick();setInterval(tick,3e4)}
const y=document.getElementById("yr");if(y)y.textContent=new Date().getFullYear();
const here=location.pathname.split("/").pop()||"index.html";
document.querySelectorAll(".side a").forEach(a=>{if(a.getAttribute("href").endsWith(here))a.classList.add("on")})})();
