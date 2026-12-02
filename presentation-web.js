const videoSlides = [
  ['Cover','Slide01Cover'],['Library tasks','Slide02Problem'],['Data structures','Slide03Structures'],
  ['Lookup race','Slide04LookupRace'],['Benchmarks','Slide05Benchmarks'],['Break tests','Slide06BreakTests'],
  ['Searching','Slide07SearchRace'],['Sorting race','Slide08SortingRace']
].map(([title,file])=>({title,video:`slides/${file}.mp4`}));
const slides=[...videoSlides,{title:'Wildcard: TimSort',kind:'intro'},{title:'TimSort: natural runs',kind:'runs'},
  {title:'TimSort: stable sorting',kind:'stability'},{title:'TimSort: measured comparison',kind:'benchmark'},
  {title:'Recommendation',video:'slides/Slide09Recommendation.mp4'},{title:'Reflection and questions',video:'slides/Slide10LearnedQA.mp4'}];
const sourceURL='https://github.com/openjdk/jdk/blob/master/src/java.base/share/classes/java/util/TimSort.java';
const stage=document.querySelector('#stage'), interactive=document.querySelector('#interactive');
const videos=[document.querySelector('#vA'),document.querySelector('#vB')];
let current=-1,active=0,cleanup=()=>{},loadToken=0,benchmarkPromise;
const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
const source=`<div class="source">Algorithm reference: <a href="${sourceURL}" target="_blank" rel="noopener">OpenJDK TimSort</a></div>`;
const ascending=(start,n)=>Array.from({length:n},(_,i)=>start+i);
const initialRuns=[...ascending(33,16),...ascending(1,16).reverse(),...ascending(49,16),...ascending(17,16)];
const normalized=[...ascending(33,16),...ascending(1,16),...ascending(49,16),...ascending(17,16)];
const colors=['#58c4dd','#e5c77d','#83c9a4','#bd9ee6'];
function shell(eyebrow,title,lead,content){interactive.innerHTML=`<div class="slide"><p class="eyebrow">${eyebrow}</p><h1>${title}</h1><p class="lead">${lead}</p>${content}</div>`;}
function intro(){
 shell('Wildcard / TimSort','What if the books are already <span class="accent">almost sorted?</span>',
  'TimSort reuses existing order. That fits catalogue exports and sorted batches of new books.',
  `<div class="process">${[
   ['Find natural runs','Scan for ascending or strictly descending stretches. Reverse descending runs.',[25,42,57,34,22]],
   ['Extend short runs','Use binary insertion sort to reach a minimum run length when needed.',[20,31,42,53,64]],
   ['Merge intelligently','Combine runs while preserving equal-key order. Galloping can skip ahead during a merge.',[18,29,40,51,65]]
  ].map(([title,body,bars])=>`<article><div class="mini-bars" aria-hidden="true">${bars.map((h,i)=>`<i style="--h:${h}px;--delay:${i*.1}s"></i>`).join('')}</div><h2>${title}</h2><p>${body}</p></article>`).join('')}</div>
  <div class="summary"><div><strong>O(n)</strong><span>Best case, already ordered</span></div><div><strong>O(n log n)</strong><span>Worst-case time</span></div><div><strong>Stable</strong><span>Equal keys keep their order</span></div><div><strong>O(n)</strong><span>Worst-case extra memory</span></div></div>
  <p class="fine">Wildcard uses Java Arrays.sort(Book[], Comparator). Insertion Sort and Merge Sort remain the two custom coursework algorithms.</p>${source}`);
}
function runs(){
 shell('Wildcard / Watch the algorithm','Find order. <span class="accent">Keep it.</span>',
  '64 book numbers. Four natural runs. Follow the same books as runs are reversed and merged.',
  `<div class="step-track" aria-hidden="true">${Array.from({length:5},()=>'<span></span>').join('')}</div>
  <p id="phase-label" class="phase-label" aria-live="polite"></p>
  <div class="run-viz" role="img" aria-label="64 animated bars representing book numbers 1 to 64">${initialRuns.map((v,i)=>`<div class="book-bar" data-value="${v}" style="--value:${v};--position:${i};--color:#596473" title="Book ${v}"></div>`).join('')}</div>
  <div id="run-tags" class="run-tags"></div>
  <div class="actions"><button class="primary" id="run-play">Play animation</button><button id="run-step">Next step</button><button id="run-reset">Reset</button><span id="step-count" class="fine"></span></div>
  <p id="run-explanation" class="takeaway"></p>
  <p class="fine">For 64 elements, OpenJDK computes minrun = 16. Each run here already meets it. Pairwise merges are shown at teaching speed; the full implementation also manages a run stack and galloping.</p>${source}`);
 let phase=0,timer;
 const labels=['The catalogue arrives in four batches','Detect four natural runs','Reverse only the descending run','Merge neighbouring runs','Merge into one sorted catalogue'];
 const notes=['The books are not globally sorted, but much of the work is already done.','Each run contains 16 books. The gold run descends; the other runs ascend.','Reversing a strictly descending run makes it ascending. Equal keys are not reversed.','Two adjacent run pairs become two sorted runs of 32 books each.','All 64 books are sorted. Reusing runs avoids treating every book as unrelated.'];
 const orders=[initialRuns,initialRuns,normalized,[...ascending(1,16),...ascending(33,16),...ascending(17,16),...ascending(49,16)],ascending(1,64)];
 function update(){
  const order=orders[phase];
  for(const bar of interactive.querySelectorAll('.book-bar')){
   const value=Number(bar.dataset.value);bar.style.setProperty('--position',order.indexOf(value));
   const group=phase===4?0:phase===3?(value<=16||(value>=33&&value<=48)?0:2):Math.floor(initialRuns.indexOf(value)/16);
   bar.style.setProperty('--color',phase===0?'#596473':colors[group]);
  }
  document.querySelector('#phase-label').textContent=labels[phase];document.querySelector('#run-explanation').textContent=notes[phase];
  document.querySelector('#step-count').textContent=`Step ${phase+1} of 5`;
  interactive.querySelectorAll('.step-track span').forEach((s,i)=>s.classList.toggle('done',i<=phase));
  document.querySelector('#run-tags').innerHTML=phase<3?['33 to 48','16 down to 1','49 to 64','17 to 32'].map((label,i)=>`<span style="--color:${phase===0?'#596473':colors[i]}">${phase===2&&i===1?'1 to 16':label}</span>`).join(''):phase===3?'<span style="grid-column:span 2;--color:#58c4dd">1 to 16, then 33 to 48</span><span style="grid-column:span 2;--color:#83c9a4">17 to 32, then 49 to 64</span>':'<span style="grid-column:span 4;--color:#58c4dd">1 to 64, one sorted run</span>';
  document.querySelector('#run-step').disabled=phase===4;
 }
 function stop(){clearInterval(timer);timer=null;document.querySelector('#run-play').textContent=phase===4?'Play again':'Play animation';}
 function step(){if(phase<4)phase++;update();if(phase===4)stop();}
 document.querySelector('#run-step').onclick=()=>{stop();step();};
 document.querySelector('#run-reset').onclick=()=>{stop();phase=0;update();};
 document.querySelector('#run-play').onclick=()=>{
  if(timer){stop();return;}if(phase===4){phase=0;update();}
  document.querySelector('#run-play').textContent='Pause';timer=setInterval(step,2000);
 };
 update();cleanup=()=>clearInterval(timer);
}
function stability(){
 const books=[{id:'A',year:2021},{id:'B',year:2020},{id:'C',year:2021},{id:'D',year:2019},{id:'E',year:2020},{id:'F',year:2021},{id:'G',year:2019},{id:'H',year:2020}];
 shell('Wildcard / Stability','Same year. <span class="accent">Same relative order.</span>',
  'Sort by publication year. Books from the same year should keep their original arrival order.',
  `<div class="year-key"><span style="color:${colors[0]}">2019</span><span style="color:${colors[1]}">2020</span><span style="color:${colors[2]}">2021</span></div>
  <div class="stable-shelf" role="img" aria-label="Eight books, labeled A through H, reorder by year while retaining their order within each year">${books.map((b,i)=>`<div class="stable-book" data-id="${b.id}" style="--position:${i};--color:${colors[b.year-2019]}"><span>Book ${b.id}</span><strong>${b.year}</strong><small>Arrival ${i+1}</small></div>`).join('')}</div>
  <div class="actions"><button id="stable-sort" class="primary">Sort by year</button><button id="stable-reset">Reset arrival order</button></div>
  <p id="stable-caption" class="takeaway" aria-live="polite">Watch B, E and H. All three were published in 2020.</p>
  <p class="code">Arrays.sort(books, Comparator.comparingInt(Book::getYear));</p>
  <p class="fine">Result: D, G / B, E, H / A, C, F. Stability preserves each year's arrival order without adding a second sort key.</p>${source}`);
 function position(sorted){
  const ordered=sorted?[...books].sort((a,b)=>a.year-b.year):books;
  interactive.querySelectorAll('.stable-book').forEach(b=>b.style.setProperty('--position',ordered.findIndex(x=>x.id===b.dataset.id)));
  document.querySelector('#stable-caption').textContent=sorted?'B stays before E, and E stays before H. Equal-year books keep their arrival order.':'Watch B, E and H. All three were published in 2020.';
  document.querySelector('#stable-sort').disabled=sorted;
 }
 document.querySelector('#stable-sort').onclick=()=>position(true);document.querySelector('#stable-reset').onclick=()=>position(false);
}
async function benchmark(token){
 shell('Wildcard / Measured in Java','Does existing order <span class="accent">change the race?</span>',
  'Same 10,000 books. Three algorithms. Switch the input order and compare the work.',
  `<div class="benchmark-tabs" role="group" aria-label="Input order">${['Random','Sorted','Reverse','Sorted runs'].map((x,i)=>`<button data-order="${x}" aria-pressed="${i===0}">${x}</button>`).join('')}</div>
  <div class="comparison-mode"><label><input type="radio" name="metric" value="comparisons" checked> Key comparisons</label><label><input type="radio" name="metric" value="medianMs"> Median time (ms)</label></div>
  <div id="race" class="race-list" aria-live="polite"><p class="benchmark-loading">Loading measured results...</p></div>
  <p id="race-takeaway" class="takeaway"></p><p id="method" class="fine"></p>
  <div class="source-links source"><a href="wildcard_results.json" target="_blank" rel="noopener">All runs and results</a><a href="https://github.com/qwlp/present/blob/main/code/WildcardBenchmark.java" target="_blank" rel="noopener">Benchmark source</a><a href="${sourceURL}" target="_blank" rel="noopener">OpenJDK algorithm</a></div>`);
 try{
  benchmarkPromise??=fetch('wildcard_results.json').then(r=>{if(!r.ok)throw Error('Results unavailable');return r.json();}).catch(e=>{benchmarkPromise=null;throw e;});
  const data=await benchmarkPromise;if(token!==loadToken)return;
  let order='Random',metric='comparisons';
  const conclusions={Random:'Random data has fewer useful runs. Compare the measurements before declaring a winner.',Sorted:'One ascending run: TimSort checks the existing order instead of rebuilding it.',Reverse:'One strictly descending run can be reversed in linear time.', 'Sorted runs':'Ten sorted batches arrive in reverse batch order. TimSort can reuse the order inside each batch.'};
  function draw(){
   const rows=data.results.filter(r=>r.order===order),max=Math.max(...rows.map(r=>r[metric]));
   document.querySelector('#race').innerHTML=rows.map((r,i)=>`<div class="race-row"><div class="race-name ${i===2?'wild':''}">${r.algorithm}</div><div class="race-track"><div class="race-fill" style="--width:${r[metric]/max*100}%"></div></div><div class="race-value">${metric==='comparisons'?r.comparisons.toLocaleString():r.medianMs.toFixed(4)}<small>${metric==='comparisons'?'comparisons':'ms, median of '+data.runs}</small></div></div>`).join('');
   document.querySelector('#race-takeaway').textContent=conclusions[order];
   document.querySelector('#method').textContent=`Java ${data.java}. ${data.warmups} warm-ups, ${data.runs} timed runs per case; median shown. Identical input copies, copying excluded. Comparisons counted separately. All outputs checked. TimSort is the JDK implementation; the other two are custom code. These local timings are illustrative and vary by machine and JVM.`;
   interactive.querySelectorAll('[data-order]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.order===order)));
  }
  interactive.querySelectorAll('[data-order]').forEach(b=>b.onclick=()=>{order=b.dataset.order;draw();});
  interactive.querySelectorAll('[name=metric]').forEach(input=>input.onchange=()=>{metric=input.value;draw();});draw();
 }catch(error){if(token===loadToken)document.querySelector('#race').innerHTML='<p>Could not load results. <button id="retry-results">Retry</button></p>';document.querySelector('#retry-results')?.addEventListener('click',()=>benchmark(token));}
}
function showSlide(index,{hash=true}={}){
 if(index<0||index>=slides.length)return;
 cleanup();cleanup=()=>{};current=index;const token=++loadToken;const slide=slides[index];
 videos.forEach(v=>{v.pause();v.onloadedmetadata=null;v.classList.remove('active');});document.querySelector('#video-error').hidden=true;
 interactive.hidden=Boolean(slide.video);interactive.innerHTML='';
 if(slide.video){
  const incoming=videos[1-active];active=1-active;
  if(incoming.getAttribute('src')!==slide.video)incoming.src=slide.video;
  incoming.currentTime=0;incoming.classList.add('active');
  if(!reduced)incoming.play().catch(()=>{});
  else incoming.onloadedmetadata=()=>{if(token===loadToken)incoming.currentTime=Math.max(0,incoming.duration-.1);};
  const next=slides[index+1];if(next?.video){const standby=videos[1-active];standby.src=next.video;standby.load();}
 }else{
  if(slide.kind==='intro')intro();else if(slide.kind==='runs')runs();else if(slide.kind==='stability')stability();else benchmark(token);
 }
 document.querySelector('#hud').textContent=`${index+1} / ${slides.length}`;
 const bar=document.querySelector('#bar');bar.style.width=`${(index+1)/slides.length*100}%`;bar.setAttribute('aria-valuenow',String(index+1));
 document.querySelector('#previous').disabled=index===0;document.querySelector('#next').disabled=index===slides.length-1;
 document.title=`${slide.title} | Riverside Library`;
 if(hash)history.replaceState(null,'',`#slide-${index+1}`);
}
document.querySelector('#previous').onclick=()=>showSlide(current-1);document.querySelector('#next').onclick=()=>showSlide(current+1);
document.querySelector('#replay').onclick=()=>showSlide(current);
document.querySelector('#retry').onclick=()=>showSlide(current);
async function fullscreen(){try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen();}catch{document.querySelector('#fullscreen').textContent='Fullscreen unavailable';}}
document.querySelector('#fullscreen').onclick=fullscreen;
document.querySelector('#help-toggle').onclick=()=>{const help=document.querySelector('#help');help.hidden=!help.hidden;document.querySelector('#help-toggle').setAttribute('aria-expanded',String(!help.hidden));};
videos.forEach(v=>v.addEventListener('error',()=>{if(slides[current]?.video&&v===videos[active])document.querySelector('#video-error').hidden=false;}));
let lastSwipe=0;
stage.addEventListener('click',e=>{if(Date.now()-lastSwipe<500)return;if(slides[current]?.video&&!e.target.closest('button'))showSlide(current+(e.clientX<innerWidth*.2?-1:1));});
let touchStart;
stage.addEventListener('touchstart',e=>{touchStart={x:e.touches[0].clientX,y:e.touches[0].clientY};},{passive:true});
stage.addEventListener('touchend',e=>{if(!touchStart||e.target.closest('button,input,a'))return;const dx=e.changedTouches[0].clientX-touchStart.x,dy=e.changedTouches[0].clientY-touchStart.y;if(Math.abs(dx)>70&&Math.abs(dx)>Math.abs(dy)*1.5){e.preventDefault();lastSwipe=Date.now();showSlide(current+(dx<0?1:-1));}touchStart=null;},{passive:false});
window.addEventListener('keydown',e=>{
 if(e.target.closest('input,select,textarea,a')||(e.target.closest('button')&&['Space','Enter'].includes(e.code)))return;
 if(['ArrowRight','Space','PageDown','Enter'].includes(e.code)){e.preventDefault();showSlide(current+1);}
 else if(['ArrowLeft','PageUp','Backspace'].includes(e.code)){e.preventDefault();showSlide(current-1);}
 else if(e.code==='KeyR')showSlide(current);else if(e.code==='KeyF')fullscreen();else if(e.code==='Home'){e.preventDefault();showSlide(0);}else if(e.code==='End'){e.preventDefault();showSlide(slides.length-1);}
});
function fromHash(){const match=location.hash.match(/^#slide-(\d+)$/);return match?Math.max(0,Math.min(slides.length-1,Number(match[1])-1)):0;}
window.addEventListener('hashchange',()=>showSlide(fromHash(),{hash:false}));
showSlide(fromHash());
