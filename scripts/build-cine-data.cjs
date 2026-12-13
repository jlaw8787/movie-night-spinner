/* data/cine.json for the cinematic stage (cinema.js): per film, the glow accent, the venue and one wide still.
   Built from data/film-palette.json, data/film-flavour.json and data/film-stills.json, so a new film picks it up
   with the rest of build-data. Kept small so phones load it in one go. */
const fs=require('fs'),path=require('path');
const D=p=>JSON.parse(fs.readFileSync(path.join(__dirname,'..','data',p),'utf8'));
const films=D('films.json'),pal=D('film-palette.json'),fla=D('film-flavour.json'),st=D('film-stills.json');
const out={};
for(const f of films){
  const id=f.id||`${f.title} (${f.year})`,o={};
  if(pal[id]&&pal[id].accent)o.g=pal[id].accent;
  if(fla[id]&&fla[id].venue)o.v=fla[id].venue;
  const s=(st[id]||[]).find(x=>x&&x[0]&&x[1]>=x[2]);if(s)o.s=s[0];
  out[id]=o;
}
fs.writeFileSync(path.join(__dirname,'..','data','cine.json'),JSON.stringify(out));
console.log(`cine.json: ${Object.keys(out).length} films, ${Object.values(out).filter(o=>o.s).length} with a still`);
