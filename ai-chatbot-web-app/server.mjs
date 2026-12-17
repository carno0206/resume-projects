import http from 'node:http';
const base=(process.env.AI_BASE_URL||'https://api.openai.com/v1').replace(/\/$/,'');
const key=process.env.AI_API_KEY, model=process.env.AI_MODEL;
function send(res,status,data){res.writeHead(status,{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store'});res.end(JSON.stringify(data))}
const server=http.createServer(async(req,res)=>{
 if(req.method!=='POST'||req.url!=='/api/chat')return send(res,404,{error:'Not found'});
 if(!key||!model)return send(res,503,{error:'Set AI_API_KEY and AI_MODEL in .env, then restart the server.'});
 if(!req.headers['content-type']?.startsWith('application/json'))return send(res,415,{error:'Expected JSON'});
 let body='';
 try{for await(const chunk of req){body+=chunk;if(Buffer.byteLength(body)>100000){send(res,413,{error:'Request too large'});return;}}}catch{return send(res,400,{error:'Invalid request'})}
 let messages;try{({messages}=JSON.parse(body))}catch{return send(res,400,{error:'Invalid JSON'})}
 if(!Array.isArray(messages)||!messages.length||messages.length>20||messages.some(m=>!m||!['user','assistant'].includes(m.role)||typeof m.content!=='string'||!m.content.trim()||m.content.length>20000)||messages.at(-1).role!=='user')return send(res,400,{error:'Invalid messages'});
 try{const upstream=await fetch(base+'/chat/completions',{method:'POST',headers:{'Content-Type':'application/json',Authorization:'Bearer '+key},body:JSON.stringify({model,messages:[{role:'system',content:'Be helpful and accurate. State uncertainty explicitly. Do not invent facts, citations or sources. Ask for clarification when necessary. For current facts, explain if you cannot verify them. Distinguish facts from assumptions.'},...messages.map(({role,content})=>({role,content}))]}),signal:AbortSignal.timeout(60000)});if(!upstream.ok)return send(res,502,{error:'AI provider returned status '+upstream.status+'. Check credentials, model and billing.'});const data=await upstream.json(), reply=data.choices?.[0]?.message?.content;if(typeof reply!=='string'||!reply.trim())return send(res,502,{error:'No text reply received'});return send(res,200,{reply:reply.trim(),warning:'AI-generated response; verify important facts independently.'})}catch{return send(res,502,{error:'Could not reach the AI provider. Check configuration and connection.'})}
});
server.listen(3001,'127.0.0.1',()=>console.log('Chat API listening on http://127.0.0.1:3001'));
