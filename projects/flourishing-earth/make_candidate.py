from pathlib import Path
s=Path('source/portable(1).html').read_text()
def change(a,b,expect=1):
 global s
 assert s.count(a)==expect,(a,s.count(a))
 s=s.replace(a,b)
change('class="source-button" data-action="source"', 'class="source-button" data-action="source" aria-label="Data provenance"')
change('function renderOverlay(which){','let overlayOpener = null;\nfunction renderOverlay(which){')
change("function closeOverlay(){document.getElementById('overlay-root').innerHTML=''; document.body.classList.remove('drawer-open');}", """function closeOverlay(){
 const root=document.getElementById('overlay-root'); if(!root.firstElementChild)return;
 root.innerHTML=''; document.body.classList.remove('drawer-open');
 if(overlayOpener?.isConnected)overlayOpener.focus();
 overlayOpener=null;
}""")
change("if(action==='source' || action==='alerts'){state.showAlert=false;renderOverlay(action);return;}", "if(action==='source' || action==='alerts'){state.showAlert=false;overlayOpener=b;renderOverlay(action);return;}")
change("document.addEventListener('keydown',event=>{if(event.key==='Escape')closeOverlay();});","""document.addEventListener('keydown',event=>{
 const dialog=document.querySelector('.drawer');if(!dialog)return;
 if(event.key==='Escape'){event.preventDefault();closeOverlay();return;}
 if(event.key!=='Tab')return;
 const ordered=[...dialog.querySelectorAll('button:not([disabled]),a[href]')];
 const first=ordered[0],last=ordered.at(-1),active=document.activeElement;
 if(!first){event.preventDefault();dialog.focus();return;}
 if(!ordered.includes(active)||(!event.shiftKey&&active===last)||(event.shiftKey&&active===first)){
  event.preventDefault();(event.shiftKey?last:first).focus();
 }
});""")
change("if(action==='download-regions'){downloadCSV(", "if(action==='download-regions'){if(!validation.ok){toast('Export blocked: example data failed numeric validation.');return;}downloadCSV(")
change('data-action="download-regions">','data-action="download-regions" ${validation.ok?\'\':\'disabled title="Export blocked: numeric validation errors"\'}>',3)
Path('candidate/flourishing-earth-candidate.html').write_text(s)
