import {test} from 'node:test';
import assert from 'node:assert/strict';
import {spawn} from 'node:child_process';
import {mkdtemp,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
const base='http://127.0.0.1:3002/api/';
async function request(path,method='GET',data,cookie){const r=await fetch(base+path,{method,headers:{...(data?{'Content-Type':'application/json'}:{}),...(cookie?{Cookie:cookie}:{})},body:data?JSON.stringify(data):undefined});return {status:r.status,body:await r.json(),cookie:r.headers.get('set-cookie')?.split(';')[0]}}
test('registration, session, CRUD, user isolation, logout',async t=>{
 const dir=await mkdtemp(join(tmpdir(),'todo-ci-'));
 const child=spawn(process.execPath,[new URL('../todo-list-app/server.mjs',import.meta.url).pathname],{env:{...process.env,TASK_DB:join(dir,'test.sqlite')},stdio:'inherit'});
 t.after(async()=>{if(child.exitCode===null){await new Promise(resolve=>{child.once('exit',resolve);child.kill()})}await rm(dir,{recursive:true,force:true})});
 for(let i=0;i<50;i++){try{if((await request('tasks')).status===401)break}catch{}await new Promise(r=>setTimeout(r,100))}
 assert.equal((await request('tasks')).status,401);
 const alice=await request('register','POST',{name:'alice',password:'Password123'});assert.equal(alice.status,200);assert.ok(alice.cookie);
 assert.equal((await request('register','POST',{name:'alice',password:'Password123'})).status,409);
 const task=await request('tasks','POST',{title:'Study'},alice.cookie);assert.equal(task.status,201);const id=task.body.tasks[0].id;
 assert.equal((await request('tasks/'+id,'PATCH',{done:true},alice.cookie)).body.tasks[0].done,true);
 const bob=await request('register','POST',{name:'bob',password:'Password456'});assert.equal(bob.status,200);assert.deepEqual(bob.body.tasks,[]);
 assert.equal((await request('tasks/'+id,'DELETE',undefined,bob.cookie)).status,404);
 assert.equal((await request('tasks/'+id,'PATCH',{title:'Changed'},bob.cookie)).status,404);
 assert.equal((await request('login','POST',{name:'alice',password:'incorrect'})).status,401);
 const login=await request('login','POST',{name:'alice',password:'Password123'});assert.equal(login.status,200);assert.equal(login.body.tasks[0].title,'Study');
 assert.equal((await request('tasks/'+id,'DELETE',undefined,login.cookie)).body.tasks.length,0);
 assert.equal((await request('logout','POST',undefined,login.cookie)).status,200);
 assert.equal((await request('tasks','GET',undefined,login.cookie)).status,401);
});
