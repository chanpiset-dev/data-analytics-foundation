(() => {
  const NS = 'http://www.w3.org/2000/svg';
  const C = ['#287f9c', '#b45309', '#5b8c5a', '#7257a5'];
  const configs = {
    '1.1': {title:'正午の観測値と連続的な気温変化', kind:'line-scatter'},
    '1.4': {title:'日ごとの気温と平均', kind:'daily-records'},
    '2.1': {title:'検索目的を成功率と終了時間に分ける', flow:['利用者が資料を見つける','成功率を確認する','終了時間を確認する','条件を合わせて判断する']},
    '2.2': {title:'検索方式別の8試行と平均終了時間', kind:'search'},
    '2.3': {title:'店舗構成の重みによる加重変化率', interactive:'weight', xLabel:'店舗Aの重み w', yLabel:'加重変化率 R（%）'},
    '2.4': {title:'事前に定めた検索方式の判定領域', kind:'decision'},
    '2.5': {title:'目的から分析計画までの構成', flow:['目的','問い','対象・指標・比較','判断基準','分析計画']},
    '3.1': {title:'三対象における対応損失の比較', kind:'paired-loss'},
    '3.2': {title:'対象別改善量と平均改善量', kind:'improvement'},
    '3.3': {title:'対応順序が差の分散に与える影響', kind:'pairing'},
    '3.4': {title:'対象数と平均差の分散', interactive:'variance', xLabel:'対象数 n', yLabel:'分散（点²）'},
    '4.2': {title:'固定抽出と無作為抽出の所属対象', interactive:'sample'},
    '4.3': {title:'生徒単位と記録単位の通学時間', kind:'record-grain'},
    '4.4': {title:'群別率・全体率と訪問者構成比', kind:'composition-bars'},
    '4.5': {title:'構成比を変えたときの全体率', interactive:'mix', xLabel:'A群の構成比 w'},
    '4.6': {title:'母集団から得られる6標本平均', kind:'sample-means'},
    '5.1': {title:'実績と予測の符号付き誤差', kind:'error-numberline'},
    '5.2': {title:'絶対損失と二乗損失', kind:'loss-comparison'},
    '5.3': {title:'週次の実績・予測・予測誤差', kind:'forecast-errors'},
    '5.4': {title:'平均絶対誤差を固定したRMSEの変化', interactive:'rmse'},
    '5.5': {title:'代表値に応じた絶対損失と二乗損失', kind:'loss-minima'},
    '5.6': {title:'商品S・Lと方式A・BのMAE・MAPE', kind:'product-metrics'},
    '5.7': {title:'実際と予測の混同行列', kind:'confusion'}
  };
  const el = (tag, attrs = {}, text = '') => {
    const n = document.createElementNS(NS, tag);
    for (const [k,v] of Object.entries(attrs)) n.setAttribute(k, String(v));
    if (text !== '') n.textContent = String(text);
    return n;
  };
  function draw(svg, title, xLabel, yLabel, series, opts = {}) {
    const W=680,H=opts.height||330,L=76,R=22,T=24,B=58,pw=W-L-R,ph=H-T-B;
    const [xmin,xmax,ymin,ymax]=opts.domain; svg.dataset.domainXmin=xmin; svg.dataset.domainXmax=xmax; svg.dataset.domainYmin=ymin; svg.dataset.domainYmax=ymax; svg.dataset.plotBounds=JSON.stringify({W,H,L,R,T,B});
    svg.dataset.seriesData=JSON.stringify(series.map(s=>({name:s.name,type:s.bar?'bar':s.line?'line':'marker',points:s.points||[]})));
    const X=x=>L+(x-xmin)/(xmax-xmin)*pw, Y=y=>T+ph-(y-ymin)/(ymax-ymin)*ph;
    svg.setAttribute('viewBox',`0 0 ${W} ${H}`); svg.setAttribute('role','img'); svg.setAttribute('aria-label',title);
    svg.append(el('title',{},title));
    (opts.xticks||[]).forEach(x=>{svg.append(el('line',{x1:X(x),y1:T,x2:X(x),y2:T+ph,stroke:'#e0e6eb'}));svg.append(el('text',{x:X(x),y:T+ph+20,'text-anchor':'middle',class:'figure-label'},(opts.xlabels&&opts.xlabels[x])??x));});
    (opts.yticks||[]).forEach(y=>{svg.append(el('line',{x1:L,y1:Y(y),x2:L+pw,y2:Y(y),stroke:'#e0e6eb'}));svg.append(el('text',{x:L-10,y:Y(y)+4,'text-anchor':'end',class:'figure-label'},opts.yformat?opts.yformat(y):y));});
    svg.append(el('path',{d:`M${L} ${T}V${T+ph}H${L+pw}`,fill:'none',stroke:'#526574','stroke-width':1.5}));
    if (xLabel) svg.append(el('text',{x:L+pw/2,y:H-12,'text-anchor':'middle',class:'axis-label'},xLabel));
    if (yLabel) svg.append(el('text',{x:17,y:T+ph/2,transform:`rotate(-90 17 ${T+ph/2})`,'text-anchor':'middle',class:'axis-label'},yLabel));
    const legend=document.createElement('div'); legend.className='figure-legend';
    series.forEach((s,j)=>{
      const color=s.color||C[j%C.length], pts=s.points||[];
      if (s.fillRegion) svg.append(el('polygon',{points:s.fillRegion.map(([x,y])=>`${X(x)},${Y(y)}`).join(' '),fill:color,opacity:.18,stroke:color,'stroke-dasharray':'5 4'}));
      if (s.line && pts.length>1) svg.append(el('path',{d:pts.map((p,i)=>`${i?'L':'M'}${X(p[0])} ${Y(p[1])}`).join(' '),fill:'none',stroke:color,'stroke-width':2.5,'stroke-dasharray':s.dash||''}));
      if (s.bar) pts.forEach(([x,y])=>{const bw=s.barWidth||Math.max(9,pw/(Math.max(pts.length,8)*1.8));const y0=Y(0), yy=Y(y);svg.append(el('rect',{x:X(x)-bw/2,y:Math.min(y0,yy),width:bw,height:Math.max(1,Math.abs(y0-yy)),fill:color,opacity:.82}));});
      if (s.marker) pts.forEach(([x,y])=>{
        if (s.marker==='x') svg.append(el('path',{d:`M${X(x)-4} ${Y(y)-4}L${X(x)+4} ${Y(y)+4}M${X(x)-4} ${Y(y)+4}L${X(x)+4} ${Y(y)-4}`,stroke:color,'stroke-width':2.2}));
        else svg.append(el('circle',{cx:X(x),cy:Y(y),r:s.marker==='large'?6:4.5,fill:s.hollow?'white':color,stroke:color,'stroke-width':2,...(s.selected?{'data-selected-point':'true','data-selected-x':x,'data-selected-y':y}:{})}));
      });
      (s.vlines||[]).forEach(x=>svg.append(el('line',{x1:X(x),y1:T,x2:X(x),y2:T+ph,stroke:color,'stroke-width':2,'stroke-dasharray':'6 4','class':'interactive-guide','data-guide-x':x})));
      (s.hlines||[]).forEach(y=>svg.append(el('line',{x1:L,y1:Y(y),x2:L+pw,y2:Y(y),stroke:color,'stroke-width':2,'stroke-dasharray':'6 4','class':'interactive-guide','data-guide-y':y})));
      if(s.labelAt) svg.append(el('text',{x:X(s.labelAt[0])+7,y:Y(s.labelAt[1])-7,class:'figure-label'},s.annotation||''));
      const item=document.createElement('span'); item.className='figure-legend-item';
      const swatch=document.createElement('i'); if(s.dash)swatch.dataset.dashed='true'; swatch.className='figure-swatch '+(s.bar?'bar':s.marker==='x'?'x':s.line?'line':'dot'); swatch.style.setProperty('--swatch',color); item.append(swatch,document.createTextNode(s.name)); legend.append(item);
    });
    return legend;
  }
  function frame(slot,cfg){slot.replaceChildren();const fig=document.createElement('div');fig.className='part-figure';slot.append(fig);return fig;}
  function panel(fig,title){const h=document.createElement('h4');h.className='panel-heading';h.textContent=title;fig.append(h);const svg=el('svg');svg.classList.add('responsive-figure');fig.append(svg);return svg;}
  function addPlot(fig,title,x,y,s,opts){const svg=el('svg');svg.classList.add('responsive-figure');fig.append(svg);const legend=draw(svg,title,x,y,s,opts);if(legend.children.length)fig.append(legend);return svg;}
  function flow(svg,cfg){const n=cfg.flow.length,H=48+n*62;svg.setAttribute('viewBox',`0 0 620 ${H}`);svg.setAttribute('role','img');svg.setAttribute('aria-label',cfg.title);svg.append(el('title',{},cfg.title));cfg.flow.forEach((t,i)=>{const y=12+i*62;svg.append(el('rect',{x:130,y,width:340,height:42,rx:7,fill:'#edf4f8',stroke:'#6b8795'}),el('text',{x:300,y:y+27,'text-anchor':'middle',class:'axis-label'},t));if(i<n-1)svg.append(el('path',{d:`M300 ${y+42}v17m-6-6 6 6 6-6`,fill:'none',stroke:'#526574','stroke-width':2}));});}
  function parallelFlow(svg,cfg){
    svg.setAttribute('viewBox','0 0 420 242');svg.setAttribute('role','img');svg.setAttribute('aria-label',cfg.title);
    svg.dataset.flowEdges=JSON.stringify([['purpose','success'],['purpose','duration'],['success','decision'],['duration','decision']]);
    svg.append(el('title',{},cfg.title));
    const box=(x,y,w,h,lines)=>{svg.append(el('rect',{x,y,width:w,height:h,rx:7,fill:'#edf4f8',stroke:'#6b8795'}));lines.forEach((line,i)=>svg.append(el('text',{x:x+w/2,y:y+h/2+(i-(lines.length-1)/2)*19+5,'text-anchor':'middle',class:'axis-label'},line)));};
    const arrow=(d)=>svg.append(el('path',{d,fill:'none',stroke:'#526574','stroke-width':1.8,'stroke-linejoin':'round'}));
    box(48,5,324,48,['利用者が必要な資料を','見つけやすくする']);
    arrow('M210 53 V71 H105 V91 M100 85 L105 91 L110 85 M210 71 H315 V91 M310 85 L315 91 L320 85');
    box(5,94,200,60,['成功率','制限時間内の発見割合']);
    box(215,94,200,60,['平均終了時間','全試行の終了までの時間']);
    arrow('M105 154 V173 H210 M315 154 V173 H210 V191 M205 185 L210 191 L215 185');
    box(48,194,324,43,['条件を合わせて判断する']);
  }
  function makeControls(fig,kind,cfg){const box=document.createElement('div');box.className='figure-controls';const input=document.createElement('input');input.type='range';input.setAttribute('aria-label',cfg.xLabel||'Parameter');const output=document.createElement('output');output.setAttribute('aria-live','polite');output.className='figure-output';const btn=(label,handler)=>{const b=document.createElement('button');b.type='button';b.textContent=label;b.addEventListener('click',handler);box.append(b);return b;};box.append(input,output);const playKinds=['weight','variance','mix','rmse'];let timer=null;let update=()=>{};if(playKinds.includes(kind)){btn('Play',()=>{if(timer) return;timer=setInterval(()=>{let v=Number(input.value)+Number(input.step);if(v>Number(input.max))v=Number(input.min);input.value=String(v);update();},90);});btn('Pause',()=>{clearInterval(timer);timer=null;});}if(kind==='sample')btn('Resample',()=>{});btn('Reset',()=>{clearInterval(timer);timer=null;input.value=kind==='weight'?'100':kind==='variance'?'10':kind==='mix'?'10':'0';update();});input.addEventListener('input',()=>update());fig.append(box);return {input,output,setUpdate:f=>{update=f;},refresh:()=>update()};}
  function render(slot){const id=slot.dataset.figure,cfg=configs[id];if(!cfg)return;const fig=frame(slot,cfg);const svg=el('svg');svg.classList.add('responsive-figure');fig.append(svg);
    if(cfg.flow){if(id==='2.1')parallelFlow(svg,cfg);else flow(svg,cfg);return;}
    if(cfg.interactive){
      const kind=cfg.interactive,ui=makeControls(fig,kind,cfg), input=ui.input, out=ui.output;
      if(kind==='sample'){
        input.remove();const btns=fig.querySelector('.figure-controls');let seed=20261208, sample=[1,3,7,14,18];const drawCells=()=>{svg.replaceChildren();svg.setAttribute('viewBox','0 0 620 335');svg.setAttribute('role','img');svg.setAttribute('aria-label','値0から19の固定抽出と無作為抽出の所属対象を別々に表示する。');svg.dataset.sampleValues=JSON.stringify({fixed:[0,1,2,3,4],random:sample});svg.append(el('title',{},'固定抽出と無作為抽出の所属'));for(let v=0;v<20;v++){const x=54+(v%5)*104,y=24+Math.floor(v/5)*58,fix=v<5,rnd=sample.includes(v),both=fix&&rnd;const fill=both?'#e9def6':fix?'#f9e1bf':rnd?'#cfe8ef':'#f3f5f7';svg.append(el('rect',{x,y,width:78,height:40,rx:5,fill,stroke:both?'#7257a5':fix?'#b45309':rnd?'#287f9c':'#9aaab3','stroke-width':both?3:fix||rnd?2:1}),el('text',{x:x+39,y:y+(both?16:25),'text-anchor':'middle',class:'axis-label'},v));if(both)svg.append(el('text',{x:x+39,y:y+34,'text-anchor':'middle',class:'figure-label'},'重複'));}svg.append(el('text',{x:68,y:286,class:'legend-label'},'固定抽出：値0〜4'),el('text',{x:310,y:286,class:'legend-label'},`無作為抽出：${sample.join(', ')}`));const o=fig.querySelector('output');if(o)o.textContent=`無作為抽出：${sample.join('、')}; 平均 ${(sample.reduce((a,b)=>a+b,0)/5).toFixed(1)}。重複表示は両方に属する対象。`;};const res=btns.querySelector('button');res.textContent='Resample';res.addEventListener('click',()=>{const rand=()=>{seed=(1664525*seed+1013904223)>>>0;return seed/4294967296;};const pool=Array.from({length:20},(_,i)=>i);for(let i=19;i>0;i--){const j=Math.floor(rand()*(i+1));[pool[i],pool[j]]=[pool[j],pool[i]];}sample=pool.slice(0,5).sort((a,b)=>a-b);drawCells();});const reset=btns.querySelectorAll('button')[1];reset.addEventListener('click',()=>{seed=20261208;sample=[1,3,7,14,18];drawCells();});drawCells();return;
      }
      const set=(min,max,step,val)=>{input.min=min;input.max=max;input.step=step;input.value=val;};
      if(kind==='weight'){set('0','120','1','100');ui.setUpdate(()=>{const w=Number(input.value)/120,R=-10*w-25*(1-w);svg.replaceChildren();const curve=Array.from({length:51},(_,i)=>{const x=i/50;return[x,-10*x-25*(1-x)]});const l=draw(svg,cfg.title,cfg.xLabel,cfg.yLabel,[{name:'加重変化率 R(w)',line:true,points:curve},{name:'選択値',marker:'large',selected:true,points:[[w,R]],vlines:[w],hlines:[R]},{name:'参照重み：0.5、5/6',marker:'large',hollow:true,points:[[.5,-17.5],[5/6,-12.5]]}],{domain:[0,1,-26,-9],xticks:[0,.25,.5,.75,1],yticks:[-25,-20,-15,-10]});fig.querySelectorAll('.figure-legend').forEach(e=>e.remove());fig.append(l);out.textContent=`重み w = ${w.toFixed(3)}; 加重変化率 R = ${R.toFixed(3)}%。`;});}
      if(kind==='variance'){set('1','100','1','10');ui.setUpdate(()=>{const n=Number(input.value),a=4/n;svg.replaceChildren();const l=draw(svg,cfg.title,cfg.xLabel,cfg.yLabel,[{name:'独立：4/n',line:true,points:Array.from({length:100},(_,i)=>[i+1,4/(i+1)])},{name:'選択した n',marker:'large',selected:true,points:[[n,a]],vlines:[n],hlines:[a]},{name:'完全に共有：4',line:true,dash:'6 4',points:[[1,4],[100,4]]}],{domain:[1,100,0,4.4],xticks:[1,20,40,60,80,100],yticks:[0,1,2,3,4]});fig.querySelectorAll('.figure-legend').forEach(e=>e.remove());fig.append(l);out.textContent=`対象数 n = ${n}; 独立時の分散 = ${a.toFixed(4)}点²; 完全共有時の分散 = 4点²。`;});}
      if(kind==='mix'){set('0','100','1','10');ui.setUpdate(()=>{const w=Number(input.value)/100,r=45+50*w;svg.replaceChildren();const l=draw(svg,cfg.title,cfg.xLabel,'購入率（%）',[{name:'後の全体購入率',line:true,points:Array.from({length:51},(_,i)=>[i/50,45+50*i/50])},{name:'選択した構成',marker:'large',selected:true,points:[[w,r]],vlines:[w],hlines:[r]},{name:'前の全体購入率：85%',line:true,dash:'6 4',points:[[0,85],[1,85]]},{name:'交点：w = 0.8',marker:'large',hollow:true,points:[[.8,85]]}],{domain:[0,1,40,100],xticks:[0,.2,.4,.6,.8,1],yticks:[40,50,60,70,80,90,100]});fig.querySelectorAll('.figure-legend').forEach(e=>e.remove());fig.append(l);out.textContent=`A群の構成比 w = ${w.toFixed(2)}; 後の全体購入率 = ${r.toFixed(1)}%; 前との差 = ${(r-85).toFixed(1)}パーセントポイント。`;});}
      if(kind==='rmse'){
        set('0','3','0.1','0');
        const controls=fig.querySelector('.figure-controls');
        svg.remove();
        const makePanel=title=>{const section=document.createElement('section');section.className='figure-panel';const h=document.createElement('h4');h.className='panel-heading';h.textContent=title;const plot=el('svg');plot.classList.add('responsive-figure');section.append(h,plot);fig.append(section);return {section,plot};};
        const first=makePanel('誤差の配分'), second=makePanel('MAEを固定したRMSE');
        fig.append(controls);
        ui.setUpdate(()=>{
          const t=Number(input.value),e=9-2*t,r=Math.sqrt((2*t*t+e*e)/3);
          first.section.querySelectorAll('.figure-legend').forEach(node=>node.remove());
          second.section.querySelectorAll('.figure-legend').forEach(node=>node.remove());
          first.plot.replaceChildren();second.plot.replaceChildren();
          const legend1=draw(first.plot,'誤差の配分','週','絶対誤差（個/週）',[{name:'絶対誤差',bar:true,points:[[1,t],[2,t],[3,e]]},{name:'選択値',marker:'large',selected:true,points:[[3,e]]}],{domain:[0,4,0,10],xticks:[1,2,3],xlabels:{1:'1',2:'2',3:'3'},yticks:[0,2,4,6,8,10]});
          first.section.append(legend1);
          const rp=Array.from({length:31},(_,i)=>{const q=i/10;return[q,Math.sqrt((2*q*q+(9-2*q)**2)/3)]});
          const legend2=draw(second.plot,'tに対するRMSEの変化','t（個/週）','RMSE（個/週）',[{name:'RMSE',line:true,points:rp},{name:'選択した t',marker:'large',selected:true,points:[[t,r]],vlines:[t],hlines:[r]},{name:'方式A：t=0',marker:'large',hollow:true,points:[[0,Math.sqrt(27)]]},{name:'方式B：t=3',marker:'large',hollow:true,points:[[3,3]]}],{domain:[0,3,2.5,5.5],xticks:[0,.5,1,1.5,2,2.5,3],yticks:[3,3.5,4,4.5,5,5.5]});
          second.section.append(legend2);
          const mae=3;
          const state={t,mae,rmse:r,errors:[t,t,e]};
          out.dataset.mathState=JSON.stringify(state);
          out.innerHTML='選択値：t = '+t.toFixed(1)+' 個/週<br>MAE = '+mae.toFixed(3)+' 個/週<br>RMSE = '+r.toFixed(3)+' 個/週<br>方式A：t = 0、RMSE = '+Math.sqrt(27).toFixed(3)+' 個/週<br>方式B：t = 3、RMSE = 3.000 個/週';
        });
      }
      ui.refresh();return;
    }
    switch(id){
      case '1.1': {const curve=Array.from({length:97},(_,i)=>{const t=i/2;return[t,26+3*Math.sin(2*Math.PI*(t-8)/24)]});const obs=[[12,26+3*Math.sin(2*Math.PI*4/24)],[36,26+3*Math.sin(2*Math.PI*28/24)]];fig.append(draw(svg,cfg.title,'経過時間（時）','気温（℃）',[{name:'説明用の連続曲線',line:true,points:curve},{name:'正午の観測',marker:'large',points:obs}],{domain:[0,48,22,30],xticks:[0,12,24,36,48],yticks:[22,24,26,28,30]}));break;}
      case '1.4': {const records=[[1,24],[2,26],[3,25],[4,28],[5,27]];fig.append(draw(svg,cfg.title,'日','気温（℃）',[{name:'正午の気温',line:true,marker:'large',points:records},{name:'5日平均：26℃',line:true,dash:'5 4',points:[[1,26],[5,26]]}],{domain:[1,5,23,29],xticks:[1,2,3,4,5],yticks:[23,24,25,26,27,28,29]}));break;}
      case '2.2': {const rows=[{x:.95,y:30,n:'方式A・成功',c:C[0],m:'circle'},{x:1,y:40,n:'方式A・成功',c:C[0],m:'circle'},{x:1.05,y:40,n:'方式A・成功',c:C[0],m:'circle'},{x:1,y:60,n:'方式A・失敗',c:C[1],m:'x'},{x:1.95,y:20,n:'方式B・成功',c:C[0],m:'circle'},{x:2,y:30,n:'方式B・成功',c:C[0],m:'circle'},{x:2.05,y:30,n:'方式B・成功',c:C[0],m:'circle'},{x:2,y:60,n:'方式B・失敗',c:C[1],m:'x'}];fig.append(draw(svg,cfg.title,'検索方式','終了時間（秒）',[{name:'成功',marker:'large',points:rows.filter(r=>r.m==='circle').map(r=>[r.x,r.y])},{name:'失敗',marker:'x',points:rows.filter(r=>r.m==='x').map(r=>[r.x,r.y])},{name:'方式A平均：42.5秒',line:true,dash:'5 4',points:[[.5,42.5],[1.5,42.5]]},{name:'方式B平均：35秒',line:true,dash:'5 4',color:C[2],points:[[1.5,35],[2.5,35]]}],{domain:[0,3,0,65],xticks:[1,2],xlabels:{1:'方式A',2:'方式B'},yticks:[0,10,20,30,40,50,60]}));break;}
      case '2.4': fig.append(draw(svg,cfg.title,'成功率差（パーセントポイント）','終了時間差（秒）',[{name:'判定領域（両条件を満たす）',fillRegion:[[-5,-20],[20,-20],[20,-5],[-5,-5]],points:[]},{name:'観測差 (0, −7.5)',marker:'large',points:[[0,-7.5]]},{name:'成功率差の基準 −5',line:true,dash:'5 4',points:[[-5,-20],[-5,20]]},{name:'時間差の基準 −5',line:true,dash:'5 4',points:[[-20,-5],[20,-5]]}],{domain:[-20,20,-20,20],xticks:[-20,-10,-5,0,10,20],yticks:[-20,-10,-5,0,10,20]}));break;
      case '3.1': fig.append(draw(svg,cfg.title,'方式','絶対損失（点）',[{name:'対象1',line:true,marker:'large',points:[[1,5],[2,3]]},{name:'対象2',line:true,marker:'large',points:[[1,4],[2,5]]},{name:'対象3',line:true,marker:'large',points:[[1,7],[2,4]]}],{domain:[.5,2.5,0,8],xticks:[1,2],xlabels:{1:'方式A',2:'方式B'},yticks:[0,2,4,6,8]}));break;
      case '3.2': fig.append(draw(svg,cfg.title,'対象','改善量（点）',[{name:'改善量',bar:true,points:[[1,2],[2,-1],[3,3]]},{name:'平均改善量：4/3',line:true,dash:'5 4',points:[[.5,4/3],[3.5,4/3]]}],{domain:[.5,3.5,-2,4],xticks:[1,2,3],yticks:[-2,-1,0,1,2,3,4]}));break;
      case '3.3': fig.append(draw(svg,cfg.title,'対象','損失差（点）',[{name:'同順対応：1, 1, 1',line:true,marker:'large',points:[[1,1],[2,1],[3,1]]},{name:'逆順対応：−7, 1, 9',line:true,marker:'large',points:[[1,-7],[2,1],[3,9]]}],{domain:[.5,3.5,-8,10],xticks:[1,2,3],yticks:[-8,-4,0,4,8]}));break;
      case '4.3': {fig.append(draw(svg,cfg.title,'生徒','通学時間（分）',[{name:'生徒A：1記録',marker:'large',points:[[1,10]]},{name:'生徒B：3記録',marker:'large',points:[[2,20],[2.06,20],[1.94,20]]},{name:'記録平均：17.5分',line:true,dash:'5 4',points:[[.5,17.5],[2.5,17.5]]},{name:'生徒平均：15分',line:true,dash:'2 4',color:C[3],points:[[.5,15],[2.5,15]]}],{domain:[.5,2.5,0,30],xticks:[1,2],xlabels:{1:'A（1件）',2:'B（3件）'},yticks:[0,5,10,15,20,25,30]}));const note=document.createElement('p');note.className='figure-note';note.textContent='記録の重み：A=1/4、B=3/4。生徒の重み：AとBをそれぞれ1/2。';fig.append(note);break;}
      case '4.4': {svg.remove();const a=panel(fig,'群別率と全体率（購入率）');fig.append(draw(a,'群別率と全体率','期間','購入率（%）',[{name:'A群',line:true,marker:'large',points:[[1,90],[2,95]]},{name:'B群',line:true,marker:'large',points:[[1,40],[2,45]]},{name:'全体',line:true,marker:'large',color:C[3],points:[[1,85],[2,50]]}],{domain:[.5,2.5,0,100],xticks:[1,2],xlabels:{1:'前',2:'後'},yticks:[0,20,40,60,80,100]}));const b=panel(fig,'訪問者構成比');b.setAttribute('viewBox','0 0 680 250');b.setAttribute('role','img');b.setAttribute('aria-label','前後の訪問者構成比。Aは90%から10%へ、Bは10%から90%へ変化。');b.dataset.compositionData=JSON.stringify([{period:'前',A:90,B:10},{period:'後',A:10,B:90}]);b.append(el('title',{},'訪問者構成比'));[['前',90,10],['後',10,90]].forEach(([lab,A,B],i)=>{const x=230+i*150,h=150, y=30; b.append(el('rect',{x,y,width:78,height:h*A/100,fill:C[0]}),el('rect',{x,y:y+h*A/100,width:78,height:h*B/100,fill:C[1]}),el('text',{x:x+39,y:y+h+22,'text-anchor':'middle',class:'axis-label'},lab),el('text',{x:x+39,y:y+h*A/200+5,'text-anchor':'middle',class:'figure-label'},`A ${A}%`),el('text',{x:x+39,y:y+h*A/100+h*B/200+5,'text-anchor':'middle',class:'figure-label'},`B ${B}%`));});break;}
      case '4.6': fig.append(draw(svg,cfg.title,'標本平均（分）','標本数',[{name:'6個の非復元標本平均',bar:true,points:[[15,1],[20,1],[25,2],[30,1],[35,1]]},{name:'母平均：25分',line:true,dash:'5 4',color:C[1],points:[[25,0],[25,2.5]]}],{domain:[10,40,0,2.5],xticks:[10,15,20,25,30,35,40],yticks:[0,1,2]}));break;
      case '5.1': {svg.setAttribute('viewBox','0 0 680 160');svg.setAttribute('role','img');svg.setAttribute('aria-label','実績20個/週、予測17個/週と23個/週。符号付き誤差はそれぞれ過小予測3個、過大予測3個。');slot.dataset.errorNumberline=JSON.stringify({actual:20,forecasts:[17,23],errors:[3,-3],unit:'個/週'});svg.append(el('title',{},cfg.title));svg.append(el('line',{x1:90,y1:80,x2:590,y2:80,stroke:'#526574','stroke-width':2}),el('line',{x1:340,y1:42,x2:340,y2:115,stroke:C[0],'stroke-width':2,'stroke-dasharray':'6 4'}));[[215,'17','予測17\n誤差 +3',C[1]],[340,'20','実績20',C[0]],[465,'23','予測23\n誤差 −3',C[3]]].forEach(([x,n,label,c])=>{svg.append(el('circle',{cx:x,cy:80,r:7,fill:c}),el('text',{x,y:30,'text-anchor':'middle',class:'axis-label'},label),el('text',{x,y:110,'text-anchor':'middle',class:'figure-label'},n));});svg.append(el('text',{x:340,y:148,'text-anchor':'middle',class:'axis-label'},'数量（個/週）'));break;}
      case '5.2': {fig.append(draw(svg,cfg.title,'誤差 e','損失 L(e)',[{name:'絶対損失 |e|',line:true,dash:'6 4',points:Array.from({length:81},(_,i)=>{const x=-4+i/10;return[x,Math.abs(x)]})},{name:'二乗損失 e²',line:true,points:Array.from({length:81},(_,i)=>{const x=-4+i/10;return[x,x*x]})}],{domain:[-4,4,0,16],xticks:[-4,-2,0,2,4],yticks:[0,4,8,12,16]}));break;}
      case '5.3': {svg.remove();const a=panel(fig,'週次実績と予測');fig.append(draw(a,'週次実績と予測','週','販売数量（個/週）',[{name:'実績',line:true,marker:'large',color:C[0],points:[[1,20],[2,24],[3,30]]},{name:'方式A',line:true,marker:'large',color:C[1],points:[[1,20],[2,24],[3,21]]},{name:'方式B',line:true,marker:'large',color:C[2],points:[[1,17],[2,21],[3,27]]}],{domain:[.5,3.5,15,32],xticks:[1,2,3],yticks:[15,20,25,30]}));const b=panel(fig,'符号付き予測誤差（実績 − 予測）');fig.append(draw(b,'符号付き予測誤差','週','誤差（個/週）',[{name:'方式A',bar:true,color:C[1],points:[[.82,0],[1.82,0],[2.82,9]]},{name:'方式B',bar:true,color:C[2],points:[[1.18,3],[2.18,3],[3.18,3]]},{name:'誤差ゼロ',line:true,color:'#526574',points:[[.5,0],[3.5,0]]}],{domain:[.5,3.5,-2,10],xticks:[1,2,3],yticks:[-2,0,2,4,6,8,10]}));break;}
      case '5.5': {svg.remove();const x=[2,3,10],a=panel(fig,'絶対損失の合計');fig.append(draw(a,'絶対損失の合計','代表値 q','損失合計（データ単位）',[{name:'絶対損失',line:true,points:Array.from({length:121},(_,i)=>{const q=i/10;return[q,x.reduce((s,v)=>s+Math.abs(v-q),0)]})},{name:'中央値 q=3 で最小',marker:'large',points:[[3,8]],vlines:[3]}],{domain:[0,12,0,30],xticks:[0,2,3,4,6,8,10,12],yticks:[0,5,10,15,20,25,30]}));const b=panel(fig,'二乗損失の合計');fig.append(draw(b,'二乗損失の合計','代表値 q','損失合計（データ単位）²',[{name:'二乗損失',line:true,points:Array.from({length:121},(_,i)=>{const q=i/10;return[q,x.reduce((s,v)=>s+(v-q)**2,0)]})},{name:'平均 q=5 で最小',marker:'large',points:[[5,38]],vlines:[5]}],{domain:[0,12,0,150],xticks:[0,2,4,5,6,8,10,12],yticks:[0,30,60,90,120,150]}));break;}
      case '5.6': {svg.remove();const y=[10,12,8,10,100,120,80,100],A=[8,10,6,8,90,110,70,90],B=[9,11,7,9,85,105,65,85];const met=p=>({S:p.slice(0,4).reduce((s,v,i)=>s+Math.abs(y[i]-v),0)/4,L:p.slice(4).reduce((s,v,i)=>s+Math.abs(y[i+4]-v),0)/4});const mape=p=>({S:p.slice(0,4).reduce((s,v,i)=>s+100*Math.abs(y[i]-v)/y[i],0)/4,L:p.slice(4).reduce((s,v,i)=>s+100*Math.abs(y[i+4]-v)/y[i+4],0)/4});const ma=met(A),mb=met(B),pa=mape(A),pb=mape(B);slot.dataset.metrics=JSON.stringify({ma,mb,pa,pb});const a=panel(fig,'平均絶対誤差（個/週）');fig.append(draw(a,'商品別の平均絶対誤差','商品','平均絶対誤差（個/週）',[{name:'方式A',bar:true,color:C[0],points:[[.84,ma.S],[1.84,ma.L]]},{name:'方式B',bar:true,color:C[1],points:[[1.16,mb.S],[2.16,mb.L]]}],{domain:[.5,2.5,0,16],xticks:[1,2],xlabels:{1:'S',2:'L'},yticks:[0,2,4,6,8,10,12,14,16]}));const b=panel(fig,'平均絶対誤差率（%）');fig.append(draw(b,'商品別の平均絶対誤差率','商品','平均絶対誤差率（%）',[{name:'方式A',bar:true,color:C[0],points:[[.84,pa.S],[1.84,pa.L]]},{name:'方式B',bar:true,color:C[1],points:[[1.16,pb.S],[2.16,pb.L]]}],{domain:[.5,2.5,0,24],xticks:[1,2],xlabels:{1:'S',2:'L'},yticks:[0,4,8,12,16,20,24]}));break;}
      case '5.7': {svg.setAttribute('viewBox','0 0 420 255');svg.setAttribute('role','img');svg.setAttribute('aria-label','混同行列。実績不良の予測不良8件・予測正常2件、実績正常の予測不良4件・予測正常86件。');svg.dataset.confusionMatrix=JSON.stringify({actualDefective:[8,2],actualNormal:[4,86]});svg.append(el('title',{},cfg.title));svg.append(el('text',{x:262,y:22,'text-anchor':'middle',class:'axis-label'},'予測'),el('text',{x:185,y:51,'text-anchor':'middle',class:'figure-label'},'不良'),el('text',{x:339,y:51,'text-anchor':'middle',class:'figure-label'},'正常'),el('text',{x:16,y:148,transform:'rotate(-90 16 148)','text-anchor':'middle',class:'axis-label'},'実際'));[['不良',8,2],['正常',4,86]].forEach(([lab,a,b],i)=>{const y=62+i*86;svg.append(el('text',{x:102,y:y+45,'text-anchor':'end',class:'figure-label'},lab),el('rect',{x:112,y,width:146,height:76,fill:'#edf4f8',stroke:'#526574'}),el('rect',{x:266,y,width:146,height:76,fill:'#edf4f8',stroke:'#526574'}),el('text',{x:185,y:y+45,'text-anchor':'middle',class:'axis-label'},a),el('text',{x:339,y:y+45,'text-anchor':'middle',class:'axis-label'},b));});break;}
      default: break;
    }
  }
  document.addEventListener('DOMContentLoaded',()=>{const content=document.querySelector('#quarto-document-content');if(content?.querySelector('[data-part-figure]')){content.classList.add('part-i-content');const style=document.createElement('style');style.id='part-i-local-style';style.textContent="#quarto-document-content.part-i-content #fig-ch1-1-2 svg[id^=\"mermaid\"],\n#quarto-document-content.part-i-content #fig-ch4-4-1 svg[id^=\"mermaid\"] { width:min(100%,400px)!important; max-width:100%!important; min-width:0!important; margin-inline:auto!important; }\n#quarto-document-content.part-i-content #fig-ch3-3-5 svg[id^=\"mermaid\"] { width:min(100%,520px)!important; max-width:100%!important; min-width:0!important; margin-inline:auto!important; }\n#quarto-document-content.part-i-content #fig-ch2-2-1 .part-figure,\n#quarto-document-content.part-i-content #fig-ch5-5-7 .part-figure { max-width:560px; padding:.25rem; }\n#quarto-document-content.part-i-content #fig-ch2-2-1 .axis-label,\n#quarto-document-content.part-i-content #fig-ch5-5-7 .axis-label,\n#quarto-document-content.part-i-content #fig-ch5-5-7 .figure-label { font-size:16px; }\n#quarto-document-content.part-i-content #fig-ch5-5-7 .axis-label { font-size:19px; }\n#quarto-document-content.part-i-content .part-figure .figure-swatch[data-dashed=\"true\"]::before { border-top-style:dashed; }\n@media(max-width:600px) {\n #quarto-document-content.part-i-content #fig-ch2-2-1 .axis-label,\n #quarto-document-content.part-i-content #fig-ch5-5-7 .figure-label { font-size:16px; }\n #quarto-document-content.part-i-content #fig-ch5-5-7 .axis-label { font-size:20px; }\n}";document.head.append(style);}document.querySelectorAll('[data-part-figure]').forEach(render);});
})();
