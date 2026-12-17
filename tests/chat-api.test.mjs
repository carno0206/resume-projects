import {test} from 'node:test';
import assert from 'node:assert/strict';
import http from 'node:http';
import {spawn} from 'node:child_process';
test('configured mock provider, invalid requests and provider errors',async t=>{
 let mode='success', seen;
 const mock=http.createServer(async(req,res)=>{let body='';for await(const chunk of req)body+=chunk;seen=JSON.parse(body);
 res.writeHead(mode==='error'?503:200,{'Content-Type':'application/json'});res.end(JSON.stringify(mode==='empty'?{choices:[]}:{choices:[{message:{content:'Mock reply'}}]}))});
 await new Promise(r=>mock.listen(0,'127.0.0.1',r));
 const child=spawn(process.execPath,[new URL('../ai-chatbot-web-app/server.mjs',import.meta.url).pathname],{env:{...process.env,AI_API_KEY:'test-key',AI_MODEL:'test-model',AI_BASE_URL:'http://127.0.0.1:'+mock.address().port},stdio:'inherit'});
 t.after(async()=>{if(child.exitCode===null)await new Promise(r=>{child.once('exit',r);child.kill()});await new Promise(r=>mock.close(r))});
 async function call(data){const res=await fetch('http://127.0.0.1:3001/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});return {status:res.status,body:await res.json()}}
 for(let i=0;i<50;i++){try{if((await call({})).status===400)break}catch{}await new Promise(r=>setTimeout(r,100))}
 assert.equal((await call({})).status,400);
 const input={messages:[{role:'user',content:'Hello'}]};
 const answer=await call(input);assert.equal(answer.status,200);assert.equal(answer.body.reply,'Mock reply');assert.equal(seen.messages[0].role,'system');
 mode='empty';assert.equal((await call(input)).status,502);
 mode='error';assert.equal((await call(input)).status,502);
});
