// Mô phỏng DOM và mạng, chạy mã xử lý ảnh của HTML. Không gọi dịch vụ ngoài.
const fs=require('fs'),assert=require('node:assert/strict')
const source=fs.readFileSync('VietJobs_IT.html','utf8').split('<script>')[2].split('</script>')[0]
async function test(sequence,consent){
 const elements={},calls=[],choices=[],dimensions=[]
 const $=id=>elements[id]??={value:'',options:[],style:{},removeAttribute(){},replaceChildren(){},addEventListener(){},classList:{remove(){}}}
 for(const id of ['area','type'])$(id).options=[{value:id==='area'?'ha noi':'toan thoi gian'}]
 const location={hostname:'127.0.0.1',protocol:'http:',search:'?gemini'}
 const URL={createObjectURL(){return 'mock'},revokeObjectURL(){}}
 const window={confirm(){choices.push(1);return consent}}
 const document={createElement(){return {getContext(){return {fillRect(){},drawImage(){}}},toBlob(cb,mime,q){
 dimensions.push([this.width,this.height,q])
 cb(new Blob(['mock'],{type:mime}))
 }} }}
 const fetch=async(path,init)=>{
 calls.push(path)
 const status=sequence.shift()
 if(status==='cancel'){$('ocr-clear').onclick();throw Error('cancel')}
 return {status,ok:status===200,json:async()=>({title:'NodeJS',desc:'SQL',lang:'eng'})}
 }
 eval(source)
 const preview=$('ocr-preview')
 preview.naturalWidth=1360;preview.naturalHeight=420
 $('ocr-box').ondrop({preventDefault(){},dataTransfer:{files:[{type:'image/jpeg',size:59743}]}})
 preview.onload()
 $('title').value='before'
 await $('ocr-run').onclick()
 return {calls,choices:choices.length,dimensions,title:$('title').value,exp:$('experience').value,pay:$('salary').value,status:$('ocr-status').textContent}
}
async function main(){
 for(const [seq,consent,n,confirm,local,ok] of [
 [[200],false,1,0,false,true],[[504,200],false,2,0,false,true],[[504,504],false,2,1,false,false],
 [[504,504,200],true,3,1,true,true],[[400,200],true,2,1,true,true],[[502],false,1,1,false,false],
 [['cancel'],true,1,0,false,false],[[502,422],true,2,1,true,false]]){
 const r=await test(seq,consent)
 assert.equal(r.calls.length,n);assert.equal(r.choices,confirm);assert.equal(r.calls.includes('/ocr/local'),local)
 assert.equal(r.title,ok?'NodeJS':'before')
 assert.deepEqual(r.dimensions[0],[780,241,.70])
 if(local)assert.deepEqual(r.dimensions.at(-1),[1360,420,.92])
 }
 console.log('OK 8')
}
main()
