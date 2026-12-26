// Petit moteur local pour ouvrir les maquettes hors de Claude Design. Remplace celui de Claude, en plus simple.
class DCLogic{constructor(p){this.props=p||{};this.state={}}setState(o,cb){Object.assign(this.state,typeof o==='function'?o(this.state):o);this.__r()}forceUpdate(){this.__r()}}
window.DCLogic=DCLogic;
const get=(p,s)=>{p=p.trim();if(p==='true')return true;if(p==='false')return false;const v=p.split('.').reduce((a,k)=>a==null?a:a[k],s);if(v===undefined)console.error('TROU',p);return v};
const val=(t,s)=>{const m=t.match(/^\{\{([^}]+)\}\}$/);return m?get(m[1],s):t.replace(/\{\{([^}]+)\}\}/g,(_,p)=>get(p,s))};
async function load(n){const h=await(await fetch(n+'.dc.html')).text();const d=new DOMParser().parseFromString(h,'text/html');const x=d.querySelector('x-dc');const he=x.querySelector('helmet');if(he){[...he.children].forEach(c=>document.head.append(c.cloneNode(true)));he.remove()}
 return{x,C:new Function('DCLogic',d.querySelector('[data-dc-script]').textContent+';return Component')(DCLogic)}}
const cache={};const L=n=>cache[n]??=load(n);
async function mount(n,props,host){const{x,C}=await L(n);const c=new C(props);if(!c.props)c.props=props;window.comps=(window.comps||{});window.comps[n]=c;
 c.__r=()=>{host.replaceChildren(...kids(x,c.renderVals()));};c.__r()}
const kids=(n,s)=>[...n.childNodes].flatMap(k=>node(k,s));
function node(n,s){if(n.nodeType===3)return[document.createTextNode(val(n.textContent,s)??'')];if(n.nodeType!==1)return[];const t=n.localName;
 if(t==='sc-if')return val(n.getAttribute('value'),s)?kids(n,s):[];
 if(t==='sc-for')return val(n.getAttribute('list'),s).flatMap((it,i)=>kids(n,{...s,[n.getAttribute('as')]:it,$index:i}));
 if(t==='dc-import'){const p={};for(const a of n.attributes)if(!['name','hint-size'].includes(a.name))p[a.name]=val(a.value,s);const h=document.createElement('div');mount(n.getAttribute('name'),p,h);return[h]}
 const e=document.createElementNS(n.namespaceURI,t);for(const a of n.attributes){const v=val(a.value,s);if(a.name==='ref')queueMicrotask(()=>v(e));else if(typeof v==='function')e.addEventListener(a.name==='onchange'?'input':a.name.slice(2),v);else if(a.name==='value'&&t==='input')e.value=v;else e.setAttribute(a.name,v)}
 e.append(...kids(n,s));return[e]}
addEventListener('DOMContentLoaded',()=>{const n=location.pathname.split('/').pop().replace('.dc.html','');document.body.innerHTML='<div id=r></div>';mount(n,{},document.getElementById('r'))});
