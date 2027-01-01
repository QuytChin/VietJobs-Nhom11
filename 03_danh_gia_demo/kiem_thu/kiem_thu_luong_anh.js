// Mô phỏng DOM và mạng, chạy mã xử lý ảnh của HTML. Không gọi dịch vụ ngoài.
const fs=require('fs'),assert=require('node:assert/strict')
const path=require('node:path')
const file=name=>path.join(__dirname,name)
const html=fs.existsSync(file('VietJobs_IT.html'))
 ? file('VietJobs_IT.html') : file('../demo/VietJobs_IT.html')
const source=fs.readFileSync(html,'utf8').split('<script>')[2].split('</script>')[0]
async function test(sequence){
 const elements={},calls=[],choices=[],dimensions=[]
 const $=id=>elements[id]??={value:'',options:[],style:{},removeAttribute(){},replaceChildren(){},addEventListener(){},classList:{remove(){}}}
 for(const id of ['area','type'])$(id).options=[{value:id==='area'?'ha noi':'toan thoi gian'}]
 const location={hostname:'127.0.0.1',protocol:'http:',search:'?gemini'}
 const URL={createObjectURL(){return 'mock'},revokeObjectURL(){}}
 const window={confirm(){choices.push(1);return false}}
 const document={createElement(){return {getContext(){return {fillRect(){},drawImage(){}}},toBlob(cb,mime,q){
 dimensions.push([this.width,this.height,q])
 cb(new Blob(['mock'],{type:mime}))
 }} }}
 const fetch=async(path,init)=>{
 calls.push(path)
 const status=sequence.shift()
 if(status==='cancel'){$('ocr-clear').onclick();throw Error('cancel')}
 return {status,ok:status===200,json:async()=>({title:'NodeJS',desc:'SQL',salary:'15 - 30 triệu + Thưởng',experience:'Tối thiểu 1 năm'})}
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
 for(const [seq,n,ok] of [
 [[200],1,true],[[504,200],2,true],[[504,504],2,false],[[408,200],2,true],
 [[400],1,false],[[502],1,false],[['cancel'],1,false],[[422],1,false]]){
 const r=await test(seq)
 assert.deepEqual(r.calls,Array(n).fill('/ocr/gemini'))
 assert.equal(r.choices,0)
 assert.equal(r.title,ok?'NodeJS':'before')
 assert.equal(r.pay,ok?'15 - 30 triệu + Thưởng':'')
 assert.equal(r.exp,ok?'Tối thiểu 1 năm':'')
 if(n===2)assert.deepEqual(r.dimensions[1],[780,241,.70])
 assert.deepEqual(r.dimensions[0],[1360,420,.90])
 }
 console.log('OK 8')
}
main()
