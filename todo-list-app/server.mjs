import http from 'node:http';
import { DatabaseSync } from 'node:sqlite';
import { randomBytes, randomUUID, scryptSync, timingSafeEqual, createHash } from 'node:crypto';
const db = new DatabaseSync(process.env.TASK_DB || 'tasks.sqlite');
db.exec('PRAGMA foreign_keys=ON; CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL, salt TEXT NOT NULL, hash TEXT NOT NULL); CREATE TABLE IF NOT EXISTS sessions(token TEXT PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users(id), expires INTEGER NOT NULL); CREATE TABLE IF NOT EXISTS tasks(id TEXT PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users(id), title TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0);');
const hashToken = token => createHash('sha256').update(token).digest('hex');
const cookie = (token, age) => 'task_session='+token+'; HttpOnly; SameSite=Strict; Path=/; Max-Age='+age+(process.env.COOKIE_SECURE==='1'?'; Secure':'');
function send(res,status,value,headers={}) {res.writeHead(status,{'Content-Type':'application/json','Cache-Control':'no-store',...headers});res.end(JSON.stringify(value))}
function session(req){const token=req.headers.cookie?.match(/(?:^|;\s*)task_session=([a-f0-9]{64})(?:;|$)/)?.[1];return token?db.prepare('SELECT u.id,u.name,s.token FROM sessions s JOIN users u ON u.id=s.user_id WHERE s.token=? AND s.expires>?').get(hashToken(token),Date.now()):null}
async function body(req){if(!req.headers['content-type']?.startsWith('application/json'))throw Error('Expected JSON');let raw='';for await(const chunk of req){raw+=chunk;if(Buffer.byteLength(raw)>16000)throw Error('Request too large')}return JSON.parse(raw)}
const attempts=new Map();
function limited(req){const key=req.socket.remoteAddress||'local', now=Date.now();for(const [k,v] of attempts)if(v.until<=now)attempts.delete(k);const entry=attempts.get(key)||{until:now+60000,count:0};entry.count++;attempts.set(key,entry);return entry.count>15}
const tasks = id => db.prepare('SELECT id,title,done FROM tasks WHERE user_id=? ORDER BY rowid').all(id).map(t=>({...t,done:Boolean(t.done)}));
const server=http.createServer(async(req,res)=>{
 try{
  const path=new URL(req.url,'http://localhost').pathname, method=req.method;
  if(!['GET','HEAD'].includes(method)&&req.headers.origin&&new URL(req.headers.origin).host!==req.headers.host)return send(res,403,{error:'Origin not allowed'});
  if(method==='POST'&&['/api/register','/api/login'].includes(path)){
   if(limited(req))return send(res,429,{error:'Too many attempts. Try again in a minute.'});
   const {name,password}=await body(req);
   if(typeof name!=='string'||!/^[a-zA-Z0-9_]{3,30}$/.test(name)||typeof password!=='string'||password.length<8||password.length>128)return send(res,400,{error:'Use a 3–30 character username and 8–128 character password.'});
   const username=name.toLowerCase();let user=db.prepare('SELECT * FROM users WHERE name=?').get(username);
   if(path==='/api/register'){
    if(user)return send(res,409,{error:'Username unavailable'});
    const salt=randomBytes(16).toString('hex'),hash=scryptSync(password,salt,64).toString('hex');
    db.prepare('INSERT INTO users(name,salt,hash) VALUES(?,?,?)').run(username,salt,hash);
    user=db.prepare('SELECT * FROM users WHERE name=?').get(username);
   }else{
    const computed=scryptSync(password,user?.salt||'invalid-account',64);
    if(!user||!timingSafeEqual(computed,Buffer.from(user.hash,'hex')))return send(res,401,{error:'Invalid username or password'});
   }
   const old=session(req);if(old)db.prepare('DELETE FROM sessions WHERE token=?').run(old.token);
   db.prepare('DELETE FROM sessions WHERE expires<=?').run(Date.now());
   const token=randomBytes(32).toString('hex'), age=86400*7;
   db.prepare('INSERT INTO sessions VALUES(?,?,?)').run(hashToken(token),user.id,Date.now()+age*1000);
   return send(res,200,{name:user.name,tasks:tasks(user.id)},{'Set-Cookie':cookie(token,age)});
  }
  const user=session(req);
  if(method==='POST'&&path==='/api/logout'){if(user)db.prepare('DELETE FROM sessions WHERE token=?').run(user.token);return send(res,200,{ok:true},{'Set-Cookie':cookie('',0)})}
  if(!user)return send(res,401,{error:'Sign in first'});
  if(method==='GET'&&path==='/api/tasks')return send(res,200,{name:user.name,tasks:tasks(user.id)});
  if(method==='POST'&&path==='/api/tasks'){
   const {title,done}=await body(req);if(typeof title!=='string'||!title.trim()||title.trim().length>120)return send(res,400,{error:'Enter a task up to 120 characters'});
   db.prepare('INSERT INTO tasks VALUES(?,?,?,?)').run(randomUUID(),user.id,title.trim(),done===true?1:0);
   return send(res,201,{tasks:tasks(user.id)});
  }
  const match=path.match(/^\/api\/tasks\/([a-f0-9-]{36})$/);
  if(match&&['PATCH','DELETE'].includes(method)){
   const task=db.prepare('SELECT * FROM tasks WHERE id=? AND user_id=?').get(match[1],user.id);
   if(!task)return send(res,404,{error:'Task not found'});
   if(method==='DELETE')db.prepare('DELETE FROM tasks WHERE id=? AND user_id=?').run(task.id,user.id);
   else{const data=await body(req);const title=data.title??task.title,done=data.done??Boolean(task.done);if(typeof title!=='string'||!title.trim()||title.trim().length>120||typeof done!=='boolean')return send(res,400,{error:'Invalid task'});db.prepare('UPDATE tasks SET title=?,done=? WHERE id=? AND user_id=?').run(title.trim(),Number(done),task.id,user.id)}
   return send(res,200,{tasks:tasks(user.id)});
  }
  send(res,404,{error:'Not found'});
 }catch(err){if(!res.headersSent)send(res,400,{error:'Request failed. Check input and try again.'})}
});
server.listen(3002,'127.0.0.1',()=>console.log('Task API: http://127.0.0.1:3002'));
