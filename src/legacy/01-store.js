/* Learner profiles + per-profile storage. Runs first. The 'main' profile keeps the legacy key so existing progress migrates automatically. */
const PROFILES_KEY='pu-profiles-v1';
let PROFILES=(()=>{let p=null;try{p=JSON.parse(localStorage.getItem(PROFILES_KEY))}catch(e){}
 if(!p||!Array.isArray(p.list)||!p.list.length)p={active:'main',list:[{id:'main',name:'Learner 1'}]};
 p.list=p.list.filter(x=>x&&/^[a-z0-9]{1,20}$/.test(x.id)).map(x=>({id:x.id,name:String(x.name||'Learner').slice(0,30),avatar:(typeof x.avatar==='string'&&x.avatar.length<=8)?x.avatar:'',noName:!!x.noName}));
 if(!p.list.length)p.list=[{id:'main',name:'Learner 1'}];
 if(!p.list.some(x=>x.id===p.active))p.active=p.list[0].id;return p})();
function saveProfiles(){try{localStorage.setItem(PROFILES_KEY,JSON.stringify(PROFILES))}catch(e){}}
function dataKey(id){id=id||PROFILES.active;return id==='main'?'pu-academy-v2':'pu-academy-v2:'+id}
function currentProfile(){return PROFILES.list.find(p=>p.id===PROFILES.active)||PROFILES.list[0]}
const STORED=(()=>{let o={};try{o=JSON.parse(localStorage.getItem(dataKey())||'{}')||{}}catch(e){}return o})();
const IS_FIRST_RUN=!(()=>{try{return localStorage.getItem(dataKey())}catch(e){return true}})();
const XS={lab:(STORED.lab&&typeof STORED.lab==='object')?STORED.lab:{},skip:typeof STORED.skip==='string'?STORED.skip:'',quiz:(STORED.quiz&&typeof STORED.quiz==='object')?STORED.quiz:{}};

