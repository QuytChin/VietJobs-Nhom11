// Chạy từ kho mã nguồn hoặc bản ghép DACKHM.
const fs=require('fs'),assert=require('assert')
const path=require('node:path')
const file=name=>path.join(__dirname,name)
const html=fs.existsSync(file('VietJobs_IT.html'))
 ? file('VietJobs_IT.html') : file('../demo/VietJobs_IT.html')
const data={},document={getElementById(id){return data[id]??={value:'',add(){},insertRow(){return {insertCell(){return {}}}},replaceChildren(){},append(){}}},createElement(){return {style:{},append(){},querySelector(){return {style:{}}}}}},Option=class{}
const src=fs.readFileSync(process.argv[2]||html,'utf8').split('<script>')[1].split('</script>')[0]
const tests=JSON.parse(fs.readFileSync(process.argv[3]||file('KiemThu.json'),'utf8'))
const execTest=()=>{
 $('form').reset=()=>$('form').onreset()
 $('form').requestSubmit=()=>$('form').onsubmit({preventDefault(){}})
 $('example').click=()=>$('example').onclick()
 const rows=[]
 for(let [i,[title,more,e,s,expected]] of tests.entries()){
  if(i<4){$('cases').value=String(i);$('cases').onchange()}
  else{
   $('example').click()
   $('experience').value=e;$('salary').value=s
   if(more===null)for(let id of ['req','desc','title'])$(id).value=''
   else $('req').value+=' '+more
   $('form').requestSubmit()
  }
  let result=analyze();assert.deepEqual(result,analyze());let got=result.map(([v])=>v==='Tin gốc'?'G':v==='Thiếu dữ liệu'?'T':'D').join('')
  assert.equal(got,expected,title)
  if(i===11)assert.deepEqual(result.map(v=>v[1]),[e,s])
  if(i<4)fs.writeFileSync(file('demo'+i+'.svg'),receipt(result))
  rows.push([title,expected,got,...result.map(v=>v[1])])
  console.log(title,got,result.map(v=>v[1]).join(' | '))
 }
 // Các kiểm tra biên bổ sung không thay đổi bộ 20 tin đối chiếu trong CSV.
 for(const id of ['title','req','desc'])$(id).value=''
 $('experience').value='0 tháng'
 for(const s of ['0 triệu','Lương: 0 triệu','0,0 triệu','0 VND','0.000.000 đ']){
  $('salary').value=s
  $('req').value=s
  assert.deepEqual(analyze(),[['Tin gốc','0 tháng'],['Thiếu dữ liệu','Bổ sung mô tả hoặc kỹ năng']])
 }
 $('req').value='Lương 0 triệu; Lương 15 triệu'
 assert.equal(analyze()[1][1],'Lương 15 triệu')
 assert.equal(read('Lương 0–15 triệu',1),'Lương 0-15 triệu')
 console.log('Đạt 7 kiểm tra bổ sung về lương.')
 // Tin rút gọn chỉ được ước lượng khi có chức danh và đủ kỹ năng.
 $('title').value='.NET Developers (All Level)'
 $('req').value='Webform Winform MVC C#'
 $('desc').value='';$('experience').value='';$('salary').value='UP TO $1500'
 $('area').value='ha noi';$('type').value='toan thoi gian';$('en').value='0';$('sat').value='0'
 assert.match(analyze()[0][0],/^RF tin ngắn/)
 assert.equal(analyze()[1][1],'UP TO $1500')
 $('title').value='Developers';$('req').value='MVC'
 assert.equal(analyze()[0][0],'Thiếu dữ liệu')
 $('example').click()
 $('salary').value='';$('experience').value='5+ YOE in Java'
 assert.match(analyze()[1][0],/^RF có kinh nghiệm/)
 assert.equal(analyze()[1][1],'Trung điểm từ 12 triệu')
 $('experience').value='Tối đa 5 năm'
 assert.ok(!analyze()[1][0].startsWith('RF có kinh nghiệm'))
 $('experience').value='5 năm';$('salary').value='8 triệu'
 assert.equal(analyze()[1][1],'8 triệu')
 console.log('Đạt 7 kiểm tra về tin ngắn và kinh nghiệm có sẵn.')
 fs.writeFileSync(file('KiemThuJS.json'),JSON.stringify(rows,null,1))
}
eval(src+';\n('+execTest.toString()+')()')
{
 const lines=fs.readFileSync(file('KiemThu.csv'),'utf8').trim().split(/\r?\n/).slice(1)
 const rows=JSON.parse(fs.readFileSync(file('KiemThuJS.json'),'utf8'))
 const csv=v=>/[",\r\n]/.test(v)?'"'+v.replaceAll('"','""')+'"':v
 for(const [i,row] of rows.entries()){
 const clean=row.map(v=>v.replace(/^Trung điểm từ /,'Từ ').replace(/^Trung điểm dưới /,'Dưới ')).map(csv).join(',')
 assert.equal(clean,lines[i])
 }
 console.log('Đã đối chiếu',rows.length,'ca với Python.')
}
