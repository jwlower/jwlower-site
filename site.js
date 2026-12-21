{
/* hero waveform and spectrum, where present */
const sig=document.getElementById("sig"),bars=document.getElementById("bars");
if(sig&&bars){
  const comps=[{f:1,a:34},{f:3,a:18},{f:7,a:9}];
  let d="";
  for(let x=0;x<=240;x+=3){const t=x/240*2*Math.PI;const y=170-comps.reduce((s,c)=>s+c.a*Math.sin(c.f*t),0);d+=(x?"L":"M")+(20+x)+" "+y.toFixed(1)+" ";}
  sig.setAttribute("d",d);
  bars.innerHTML=comps.map((c,i)=>{const x=330+i*70,h=c.a*4.5;return `<rect x="${x}" y="${250-h}" width="34" height="${h}" rx="4" fill="${i?"#ffffff":"#ff8a65"}" opacity="${1-i*.2}"/><text x="${x+17}" y="${245-h}" text-anchor="middle" fill="#bcd8dd" font-family="Inter" font-size="12">${c.f} Hz</text>`}).join("");
}
/* contact form: a static site has no server, so it opens a ready-made email */
for(const f of document.querySelectorAll("form.ask")){
  f.addEventListener("submit",e=>{
    e.preventDefault();
    const v=id=>(document.getElementById(id)?.value||"").trim();
    const to=f.dataset.email,sent=f.querySelector(".sent");
    const body=`Name: ${v("f-name")}\nInterested in: ${v("f-kind")}\nCourse/company/project: ${v("f-topic")}\n\n${v("f-msg")}`;
    location.href=`mailto:${to}?subject=${encodeURIComponent(v("f-kind")+": "+(v("f-topic")||"question"))}&body=${encodeURIComponent(body)}`;
    sent.hidden=false;sent.textContent=`Your email app should open with this message ready. If it doesn't, write to ${to}.`;
  });
}
}
