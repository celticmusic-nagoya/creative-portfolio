(()=>{
  const expected='9314241211a8a09e6a9f11c1b998ad15c1d3eb6439275cbc1fc8bf5b3e9e1d2b';
  const links=[...document.querySelectorAll('[data-portfolio-download]')];
  if(!links.length)return;
  let busy=false;
  const status=document.createElement('p');status.setAttribute('role','status');status.setAttribute('aria-live','polite');
  status.style.cssText='position:fixed;bottom:1rem;right:1rem;left:1rem;max-width:34rem;margin-left:auto;padding:.8rem 1rem;color:#f2eee5;background:#182422;border:1px solid #d9bd83;border-radius:.35rem;z-index:9999;font:14px/1.6 system-ui,sans-serif';status.hidden=true;document.body.append(status);
  const say=s=>{status.hidden=false;status.textContent=s};
  async function download(e){
    e.preventDefault();if(busy)return;busy=true;links.forEach(a=>a.setAttribute('aria-busy','true'));
    try{
      if(!globalThis.crypto?.subtle)throw new Error('HTTPS required');
      say('PDFを準備しています…');
      const parts=await Promise.all(Array.from({length:9},(_,i)=>fetch(new URL('pdf-parts/'+String(i+1).padStart(2,'0')+'.txt',location.href),{cache:'no-cache'}).then(r=>{if(!r.ok)throw new Error('HTTP '+r.status);return r.text()})));
      if(parts.some((p,i)=>p.length!==(i===8?454892:550000)||!/^[A-Za-z0-9+/]+={0,2}$/.test(p)))throw new Error('Invalid PDF part');
      const bytes=Uint8Array.from(atob(parts.join('')),c=>c.charCodeAt(0));
      if(bytes.length!==3641169)throw new Error('Invalid PDF length');
      const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes)),x=>x.toString(16).padStart(2,'0')).join('');
      if(hash!==expected)throw new Error('Invalid PDF SHA-256');
      const url=URL.createObjectURL(new Blob([bytes],{type:'application/pdf'}));const a=document.createElement('a');a.href=url;a.download='exsa-portfolio.pdf';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),60000);say('PDFの準備が完了しました。ダウンロードをご確認ください。');
    }catch(err){say('PDFを取得できませんでした。通信環境を確認し、もう一度お試しください。');console.warn('PDF download:',err.message)}
    finally{busy=false;links.forEach(a=>a.removeAttribute('aria-busy'))}
  }
  links.forEach(a=>a.addEventListener('click',download));
})();
