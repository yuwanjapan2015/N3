// Pemakaian: node qr.js <url> <output.svg>   (butuh qrcode-terminal bawaan npm)
const fs=require('fs');
const bases=['/opt/node22','/opt/node24','/usr/local','/usr'];
let QR,L;
for(const b of bases){
  try{
    QR=require(b+'/lib/node_modules/npm/node_modules/qrcode-terminal/vendor/QRCode');
    L=require(b+'/lib/node_modules/npm/node_modules/qrcode-terminal/vendor/QRCode/QRErrorCorrectLevel');
    break;
  }catch(e){}
}
if(!QR){console.error('qrcode-terminal tidak ditemukan');process.exit(1);}
const [url,out]=process.argv.slice(2);
const q=new QR(-1,L.M);q.addData(url);q.make();
const n=q.getModuleCount(),m=2;let p='';
for(let r=0;r<n;r++)for(let c=0;c<n;c++)if(q.isDark(r,c))p+='M'+(c+m)+' '+(r+m)+'h1v1h-1z';
const t=n+2*m;
fs.writeFileSync(out,'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+t+' '+t+'" shape-rendering="crispEdges"><rect width="'+t+'" height="'+t+'" fill="#fff"/><path d="'+p+'" fill="#000"/></svg>');
