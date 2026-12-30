import fs from 'node:fs'
import path from 'node:path'
import {pathToFileURL} from 'node:url'
import {createHash} from 'node:crypto'
const dep=process.env.BLOOD_WASM || '../blood-notebook/vendor/blood-wasm/dist/direct.js';
const {load,BLOOD}=await import(pathToFileURL(path.resolve(dep)));
if(BLOOD!=='0.0.25')throw Error('Need Blood 0.0.25');
const b=await load(), rows=[];
for(const file of fs.readdirSync('text').sort()){
 if(!file.match(/^\d\d\.md$/)||process.argv[2]&&!file.match(process.argv[2]))continue
 const src=fs.readFileSync('text/'+file,'utf8').replaceAll('\r','')
 b.evaluate(':reset')
 let number=0
 for(const block of src.split(/\n\s*\n/)){
  if(!block.startsWith('!'))continue
  const [head,...lines]=block.split('\n'),code=lines.join('\n')
  const [,tag,expected]=head.match(/^!(\w*)\s*(.*)$/)
  if(['shell','lean','logic'].includes(tag)) continue
  const id=file.slice(0,2)+'.'+ ++number
  let r
  if(tag==='program'){const a=b.check(code);r={kind:a.ok?'checked':'error',text:a.text}}
  else for(const expr of code.split(/^%%$/m)){
    r=b.evaluate(expr.trim())
    if(['error','failed'].includes(r.kind))break
  }
  const ok=tag==='error'?r.kind==='error'&&r.text.includes(expected)
   :tag==='fail'?r.kind==='failed'&&r.text.includes(expected)
   :tag==='test'?r.kind==='pass'
   :tag==='value'?r.kind==='value'&&r.text===expected
   :tag==='program'?r.kind==='checked'
   :tag===''&&['quiet','defined','value','pass','type'].includes(r.kind)
  const row={id,ok,kind:r.kind,actual:r.text,type:r.type_name,hash:createHash('sha256').update(code).digest('hex')}
  rows.push(row); console.log(id,ok?'OK':'FAIL',r.kind,ok?r.text.split('\n')[0]:head+' '+r.text)
 }
}
fs.writeFileSync(process.argv[3]||'verification.json',JSON.stringify({BLOOD,rows},null,2)+'\n')
if(!rows.length||rows.some(r=>!r.ok))process.exitCode=1
