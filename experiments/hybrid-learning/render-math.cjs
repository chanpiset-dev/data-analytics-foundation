'use strict';
const fs=require('node:fs'),path=require('node:path');
const {mathjax}=require('mathjax-full/js/mathjax.js');
const {TeX}=require('mathjax-full/js/input/tex.js');
require('mathjax-full/js/input/tex/ams/AmsConfiguration.js');
const {SerializedMmlVisitor}=require('mathjax-full/js/core/MmlTree/SerializedMmlVisitor.js');
const {STATE}=require('mathjax-full/js/core/MathItem.js');
const {liteAdaptor}=require('mathjax-full/js/adaptors/liteAdaptor.js');
const {RegisterHTMLHandler}=require('mathjax-full/js/handlers/html.js');
RegisterHTMLHandler(liteAdaptor());
const doc=mathjax.document('',{InputJax:new TeX({packages:['base','ams'],formatError:(_jax,err)=>{throw err;}})});
const visitor=new SerializedMmlVisitor();
const unescape=s=>s.replace(/&quot;/g,'"').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&amp;/g,'&');
const input=process.argv[2],output=process.argv[3];
let count=0;
const html=fs.readFileSync(input,'utf8').replace(/<span class="tex( tex-block)?" data-tex="([^"]*)">[^<]*<\/span>/g,(_all,block,encoded)=>{
  const source=unescape(encoded);
  let math;
  function convert(tex,display){const out=visitor.visitTree(doc.convert(tex,{display,end:STATE.COMPILED}));if(!out.startsWith('<math')||/<merror\b/.test(out))throw new Error('Invalid math: '+tex);return out;}
  try {
    if(source.startsWith('\\begin{aligned}')&&source.endsWith('\\end{aligned}')){
      const rows=source.slice('\\begin{aligned}'.length,-'\\end{aligned}'.length).split(/\\\\/);
      if(rows.every(row=>row.split('&').length===2)){
        count++;
        const cells=rows.map(row=>{const [left,right]=row.split('&');return '<span class="eq-left">'+(left.trim()?convert(left,true):'')+'</span><span class="eq-right">'+convert(right,true)+'</span>';}).join('');
        return '<span class="tex'+(block||'')+'" data-tex="'+encoded+'"><span class="eq-grid" aria-label="'+encoded+'">'+cells+'</span></span>';
      }
    }
    math=convert(source,!!block);
  } catch(error){throw new Error('TeX '+(count+1)+': '+source+' — '+error.message);}
  // Native MathML contains no external requests. Preserve TeX as annotation.
  math=math.replace(/(<math[^>]*>)/,'$1<semantics><mrow>').replace('</math>','</mrow><annotation encoding="application/x-tex">'+encoded+'</annotation></semantics></math>');
  count++;
  return '<span class="tex'+(block||'')+'" data-tex="'+encoded+'">'+math+'</span>';
});
if(count<50)throw Error('Unexpected formula count: '+count);
fs.mkdirSync(path.dirname(output),{recursive:true});
fs.writeFileSync(output,html);
console.log('TEX_RENDER_COUNT='+count);
