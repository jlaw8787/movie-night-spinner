// static beta files + the real table-games.sql behind the same rpc paths. Time runs SPEED times faster.
const http=require('http'),fs=require('fs'),path=require('path'),{Pool}=require('pg')
const ROOT='/home/claude/reel-dinner-beta',SPEED=+process.env.SPEED||8,BASE=+process.env.BASE
const pool=new Pool({host:'/tmp/pgsock',user:'postgres',database:'postgres',max:20})
const ARG={table_join:['p_code','p_key','p_name','p_member'],table_create:['p_game','p_key','p_name','p_member','p_show'],table_look:['p_code'],table_state:['p_code','p_key'],table_move:['p_code','p_key','p_moves'],table_open:['p_code','p_key','p_round'],table_set:['p_code','p_key','p_v','p_state','p_reset'],table_out:['p_code','p_key','p_seat']}
const MT={html:'text/html',js:'text/javascript',css:'text/css',woff2:'font/woff2',webp:'image/webp',png:'image/png',jpg:'image/jpeg',svg:'image/svg+xml',json:'application/json'}
const GAMES=process.env.GAMES||ROOT+'/games'
http.createServer((q,r)=>{const u=new URL(q.url,'http://x');const m=u.pathname.match(/^\/rest\/v1\/rpc\/(\w+)$/)
 if(m){let b='';q.on('data',d=>b+=d);q.on('end',async()=>{try{const a=JSON.parse(b||'{}'),k=(ARG[m[1]]||[]).filter(x=>x in a);if(!ARG[m[1]])throw Error('no fn '+m[1])
  const z=await pool.query(`select public.${m[1]}(${k.map((x,i)=>x+' => $'+(i+1)+(x==='p_moves'||x==='p_state'?'::jsonb':'')).join(',')}) as x`,k.map(x=>typeof a[x]==='object'&&a[x]?JSON.stringify(a[x]):a[x]))
  let v=z.rows[0].x;if(m[1]==='table_state'&&v)v.now=Math.floor(BASE+(Date.now()-BASE)*SPEED)
  if((m[1]==='table_set'||m[1]==='table_move')&&v===false)fs.appendFileSync('/home/claude/bench/false.log',m[1]+' '+b.length+'\n')
  r.writeHead(200,{'content-type':'application/json'});r.end(JSON.stringify(v))}catch(e){fs.appendFileSync('/home/claude/bench/sqlerr.log',m[1]+' '+e.message+' '+b.slice(0,300)+'\n');r.writeHead(400);r.end(JSON.stringify({e:e.message}))}});return}
 if(u.pathname==='/'){r.writeHead(200,{'content-type':'text/html'});return r.end('home')}let p=u.pathname.startsWith('/games/')?path.join(GAMES,decodeURIComponent(u.pathname.slice(7))):path.join(ROOT,decodeURIComponent(u.pathname));if(!p.startsWith(ROOT)&&!p.startsWith(GAMES)){r.writeHead(403);return r.end()}
 fs.readFile(p,(e,d)=>{if(e){r.writeHead(404);return r.end('no')}r.writeHead(200,{'content-type':MT[p.split('.').pop()]||'application/octet-stream'});r.end(/ten-frames.html$/.test(p)?d+'<script>window.T=RD</script>':d)})
}).listen(+process.env.PORT||4190,()=>console.log('up'))
