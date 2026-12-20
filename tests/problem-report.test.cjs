// Problem reports (Settings, Something not right?): runs the report code from app.js on its own.
const assert=require('node:assert/strict');const fs=require('node:fs');const path=require('node:path');const vm=require('node:vm');
const root=path.resolve(__dirname,'..');
const app=fs.readFileSync(path.join(root,'app.js'),'utf8');const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
const a=app.indexOf('/* problem report: start'),b=app.indexOf('/* problem report: end */');
assert(a>0&&b>a,'problem report markers missing in app.js');
const ctx=vm.createContext({});vm.runInContext(app.slice(a,b)+';this.repDevice=repDevice;this.repErr=repErr;this.repText=repText;',ctx);
const {repDevice,repErr,repText}=ctx;
const UA={
 iphone:'Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1',
 ipadDesk:'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15',
 iphoneChrome:'Mozilla/5.0 (iPhone; CPU iPhone OS 17_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/131.0.6778.73 Mobile/15E148 Safari/604.1',
 android:'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36',
 samsung:'Mozilla/5.0 (Linux; Android 13; SM-S911B) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/26.0 Chrome/122.0.0.0 Mobile Safari/537.36',
 edge:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0',
 firefoxMac:'Mozilla/5.0 (Macintosh; Intel Mac OS X 14.6; rv:133.0) Gecko/20100101 Firefox/133.0'};
assert.equal(repDevice(UA.iphone,5),'iPhone, iOS 18.1, Safari 18.1');
assert.equal(repDevice(UA.ipadDesk,5),'iPad, Safari 18.1');
assert.equal(repDevice(UA.ipadDesk,0),'Mac, Safari 18.1');
assert.equal(repDevice(UA.iphoneChrome,5),'iPhone, iOS 17.6, Chrome 131');
assert.equal(repDevice(UA.android,5),'Android 14, Chrome 131');
assert.equal(repDevice(UA.samsung,5),'Android 13, Samsung Internet 26');
assert.equal(repDevice(UA.edge,0),'Windows, Edge 131');
assert.equal(repDevice(UA.firefoxMac,0),'Mac, Firefox 133');
assert.equal(repDevice('',0),'Unknown device');
const now=Date.UTC(2026,11,21,9);
assert.equal(repErr(null,now),'none this visit');
assert.equal(repErr({m:'x is not defined',f:'app.js',l:12,t:now-10000},now),'x is not defined (app.js line 12), just now');
assert.equal(repErr({m:'Load failed',t:now-60000},now),'Load failed, 1 minute ago');
assert.equal(repErr({m:'Boom',t:now-3*3600000},now),'Boom, over an hour ago');
const t=repText({now,when:'21 Dec 2026, 7:00 pm',screen:'Box office, Prep tab',pops:['Shopping list'],film:'Home Alone (1990)',device:'iPhone, iOS 18.1, Safari 18.1',win:'390 x 844, website',settings:'kids mode off, vegetarian on, no alcohol off, 4 guests',ver:'abc12345',err:null});
assert.match(t,/^Reel Dinner problem report\n/);
for(const line of ['Screen: Box office, Prep tab','Pop-ups open: Shopping list','Film: Home Alone (1990)','Version: abc12345','Last error: none this visit','What went wrong'])assert(t.includes(line),'report is missing: '+line);
assert(repText({now,when:'x',screen:'Galaxy Video',pops:[],device:'Mac',win:'1 x 1',settings:'s',err:null}).includes('Film: none picked yet'));
// nothing personal or sent: no email, member number, name or network call in the report code
const code=app.slice(a,b);assert(!/fetch\(|XMLHttpRequest|sendBeacon|localStorage|member/i.test(code),'report code must not send or read saved data');
// words: no em or en dashes in what people see
assert(!/[\u2013\u2014]/.test(code),'dash in report code');
const set=html.slice(html.indexOf('id="settings"'),html.indexOf('id="reqMovie"'));
for(const id of ['setRep','setRepMail','setRepMsg','setRepTxt'])assert(set.includes(`id="${id}"`),'Settings is missing #'+id);
assert(!/[\u2013\u2014]/.test(set),'dash in Settings');
assert(html.includes('sessionStorage.setItem("mns-last-err"'),'error keeper missing from the page head');
assert(html.indexOf('mns-last-err')<html.indexOf('<script src="tmdb-posters.js'),'error keeper must run before the page scripts');
assert(fs.readFileSync(path.join(root,'privacy.html'),'utf8').includes('problem report'),'privacy page does not mention problem reports');
console.log('PASS problem reports: device names for 9 browsers, error ages, report lines, nothing sent or read from saved data, Settings wired, privacy page updated.');
