(function () {
  var report = null;
  var filter = 'all';
  var query = '';
  var dialog = document.querySelector('#detail-dialog');
  var groupRoot = document.querySelector('#category-groups');
  var search = document.querySelector('#search');
  var themeToggle = document.querySelector('#theme-toggle');
  var themeToggleLabel = document.querySelector('#theme-toggle-label');
  var themeMeta = document.querySelector('meta[name="theme-color"]');
  var historyToggle = document.querySelector('#history-toggle');
  var historyLatest = document.querySelector('#history-latest');
  var historyStatus = document.querySelector('#history-status');
  var dialogReturnFocus = null;
  var dialogRequest = 0;
  var historyReports = [];
  var historyRequest = 0;
  var historyExpanded = false;
  var selectedHistoryFile = '';
  var latestHistoryFile = '';
  var articleImages = {};
  var dailyResearch = [];
  var researchEdition = null;
  var researchRequest = 0;
  function esc(value) { return String(value == null ? '' : value).replace(/[&<>"']/g, function (char) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]; }); }
  function compact(value) { var n=Number(value||0); if(n>=1000000)return (n/1000000).toFixed(n>=10000000?0:1)+'M'; if(n>=10000)return (n/1000).toFixed(n>=100000?0:1)+'k'; return new Intl.NumberFormat('en-US').format(n); }
  function date(value, options) { if(!value||isNaN(new Date(value).getTime()))return '—'; return new Intl.DateTimeFormat('zh-CN',Object.assign({timeZone:'UTC',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit'},options||{})).format(new Date(value)); }
  function researchDate(value) { var knownTime=/T\d{2}:\d{2}/.test(value||'');if(!knownTime){if(!value||isNaN(new Date(value).getTime()))return '—';return new Intl.DateTimeFormat('zh-CN',{timeZone:'UTC',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date(value));}return date(value,{year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit'})+' UTC'; }
  function newsDate(value) { if(!value)return '—';return /T\d{2}:\d{2}/.test(value)?date(value,{year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit'})+' UTC':researchDate(value)+' UTC'; }
  function signed(value) { var n=Number(value||0); return n>0?'+'+compact(n):n<0?'−'+compact(Math.abs(n)):'±0'; }
  function currentTheme() { return document.documentElement.dataset.theme==='light'?'light':'dark'; }
  function applyTheme(theme) { var light=theme==='light'; document.documentElement.dataset.theme=light?'light':'dark'; if(themeToggle){themeToggle.setAttribute('aria-pressed',String(light));themeToggle.setAttribute('aria-label',light?'切换到黑色主题':'切换到白色主题');themeToggle.title=light?'切换到黑色主题':'切换到白色主题';if(themeToggleLabel)themeToggleLabel.textContent=light?'黑色':'白色';} if(themeMeta)themeMeta.setAttribute('content',light?'#fafafa':'#050505'); try{localStorage.setItem('github-radar-theme',light?'light':'dark');}catch(e){} }
  function categories() { var map=new Map((report.projects||[]).map(function(p){return [p.repo,p];})); return (report.categories||[]).map(function(c){return Object.assign({},c,{projects:(c.projects||[]).map(function(p){var project=map.get(p.repo)||p;var image=project.image||articleImages[project.deep_dive||p.deep_dive];return image&&!project.image?Object.assign({},project,{image:image}):project;})});}); }
  function drawStats() { var ps=report.projects||[], trends=report.weekly_trending||[]; document.querySelector('#stat-projects').textContent=compact(ps.length); document.querySelector('#stat-trending').textContent=compact(trends.length); document.querySelector('#stat-stars').textContent=compact(ps.reduce(function(s,p){return s+Number(p.stars||0);},0)); document.querySelector('#stat-time').textContent=date(report.generated_at); document.querySelector('#stat-delta').textContent=signed(ps.reduce(function(s,p){return s+Number(p.delta_stars||0);},0))+' Stars since last report'; document.querySelector('#report-date').textContent='报告 · '+date(report.generated_at,{year:'numeric',timeZone:'UTC'})+' UTC'; document.querySelector('#report-sequence').textContent=report.sequence?'#'+report.sequence:''; document.querySelector('#insight-text').textContent=report.analysis||'本期报告已更新。打开项目卡片阅读详细分析。'; document.querySelector('#count-all').textContent=ps.length; }
  function drawNews() { var root=document.querySelector('#news-list'), status=document.querySelector('#news-status'), items=report.news||[], reportDay=String(report.generated_at||'').slice(0,10)||new Date().toISOString().slice(0,10), currentDay=new Date().toISOString().slice(0,10), dayLabel=reportDay===currentDay?'今天':reportDay+'（UTC）', current=items.filter(function(item){return String(item.published_at||'').slice(0,10)===reportDay;}), visible=current.length?current:items; if(!items.length){if(status)status.textContent='目前没有可读取的官方新闻。';root.innerHTML='<div class="loading-card">当前没有可读取的官方新闻。</div>';return;} if(status)status.textContent=current.length?dayLabel+'发布 · '+current.length+' 篇 · '+Array.from(new Set(current.map(function(item){return item.source||'官方来源';}))).join(' · '):dayLabel+'暂无新文章 · 显示最近 '+visible.length+' 篇'; root.innerHTML=visible.slice(0,8).map(function(item){var summary=item.summary||'打开原文查看完整更新。', image=item.image?'<div class="news-image"><img src="'+esc(item.image)+'" alt="" loading="lazy" decoding="async"></div>':'';return '<a class="news-item'+(item.image?' has-image':'')+'" href="'+esc(item.url)+'" target="_blank" rel="noreferrer">'+image+'<div class="news-item-content"><div class="news-item-top"><span class="news-source">'+esc(item.source||'官方来源')+'</span><time datetime="'+esc(item.published_at||'')+'">'+newsDate(item.published_at)+'</time></div><h3>'+esc(item.title)+'</h3><p>'+esc(summary)+'</p><span class="news-read">阅读原文 ↗</span></div></a>';}).join(''); }
  function drawResearch() {
    var root=document.querySelector('#research-list');
    if(!root||!researchEdition)return;
    document.querySelector('#daily-research-title').textContent=researchEdition.title;
    document.querySelector('#daily-research-subtitle').textContent=researchEdition.subtitle;
    document.querySelector('#daily-research-date').textContent=researchEdition.date+' · UTC · '+(researchEdition.date===new Date().toISOString().slice(0,10)?'今日研究':'研究归档');
    document.querySelector('#research-status').textContent='核验于 '+newsDate(researchEdition.checked_at)+' · '+researchEdition.coverage_note;
    document.querySelector('#research-thesis-text').textContent=researchEdition.thesis;
    document.querySelector('#research-thesis').hidden=!researchEdition.thesis;
    var checks=researchEdition.checks||[];
    document.querySelector('#research-checks').innerHTML=checks.map(function(check){return '<p><b>'+esc(check.label)+'</b> · '+esc(check.text)+'</p>';}).join('');
    document.querySelector('#research-synthesis').hidden=!checks.length;
    root.innerHTML=dailyResearch.map(function(item){return '<article class="research-card" tabindex="0" role="button" data-research-document="'+esc(item.document)+'"><div class="research-card-image"><img src="'+esc(item.image)+'" alt="" loading="lazy" decoding="async"><span>'+esc(item.availability)+'</span></div><div class="research-card-copy"><div class="research-card-meta"><span>'+esc(item.source)+'</span><time datetime="'+esc(item.published_at)+'">'+researchDate(item.published_at)+'</time></div><h3>'+esc(item.title)+'</h3><p class="research-finding">'+esc(item.finding)+'</p><p class="research-analysis">'+esc(item.analysis)+'</p><span class="research-open">查看深度分析 ↗</span></div></article>';}).join('')||'<div class="loading-card">该日期尚无深度研究文章。</div>';
  }
  async function loadResearch(editionDate) {
    if(!/^\d{4}-\d{2}-\d{2}$/.test(editionDate))return;
    var request=++researchRequest, root=document.querySelector('#research-list');
    dailyResearch=[];researchEdition=null;
    root.innerHTML='<div class="loading-card">正在加载 '+esc(editionDate)+' 深度研究…</div>';
    root.setAttribute('aria-busy','true');
    document.querySelector('#research-thesis').hidden=true;
    document.querySelector('#research-synthesis').hidden=true;
    document.querySelector('#research-status').textContent='正在读取 '+editionDate+' 研究归档…';
    try {
      var response=await fetch('data/daily-research-'+editionDate+'.json',{cache:'no-store'});
      if(!response.ok)throw new Error();
      var payload=await response.json();
      if(request!==researchRequest)return;
      if(payload.date!==editionDate||!Array.isArray(payload.stories))throw new Error();
      researchEdition=payload;dailyResearch=payload.stories;drawResearch();
    } catch(error) {
      if(request!==researchRequest)return;
      document.querySelector('#daily-research-title').textContent=editionDate+'：研究暂时无法读取';
      document.querySelector('#daily-research-date').textContent=editionDate+' · UTC';
      document.querySelector('#research-status').textContent='该日期归档读取失败；可切换日期后重试。';
      root.innerHTML='<div class="loading-card">深度研究暂时无法读取。</div>';
    } finally {
      if(request===researchRequest)root.setAttribute('aria-busy','false');
    }
  }
  async function initResearch() {
    var selector=document.querySelector('#research-date-select');
    try {
      var response=await fetch('data/daily-research-index.json',{cache:'no-store'});
      if(!response.ok)throw new Error();
      var index=await response.json(), today=new Date().toISOString().slice(0,10);
      var editions=Array.from(new Set(index.editions||[])).filter(function(day){return /^\d{4}-\d{2}-\d{2}$/.test(day)&&day<=today;}).sort().reverse();
      if(!editions.length)throw new Error();
      selector.innerHTML=editions.map(function(day){return '<option value="'+day+'">'+day+(day===today?' · 今天':'')+'</option>';}).join('');
      selector.disabled=false;
      selector.addEventListener('change',function(){loadResearch(selector.value);});
      await loadResearch(editions[0]);
    } catch(error) {
      selector.innerHTML='<option>暂无归档</option>';
      document.querySelector('#research-status').textContent='研究归档目录暂时无法读取。';
      document.querySelector('#research-list').innerHTML='<div class="loading-card">深度研究暂时无法读取。</div>';
    }
  }
  function drawWeekly() { var root=document.querySelector('#weekly-list'), items=report.weekly_trending||[]; if(!items.length){root.innerHTML='<div class="loading-card">当前无法读取 GitHub Trending。项目指标仍由 GitHub API 更新。</div>';return;} root.innerHTML=items.slice(0,18).map(function(p,i){return '<a class="weekly-item" href="https://github.com/'+encodeURIComponent(p.repo).replace(/%2F/g,'/')+'" target="_blank" rel="noreferrer"><span class="weekly-rank">TRENDING · '+String(i+1).padStart(2,'0')+'</span><span class="weekly-repo">'+esc(p.repo)+'</span><span class="weekly-stat"><span>'+esc(p.language||'Open source')+'</span><b>★ '+compact(p.stars_this_week)+'</b></span></a>';}).join(''); }
  function drawProjects() { var reportTime=Date.parse(report.generated_at)||Date.now(); var list=categories().map(function(c){return Object.assign({},c,{projects:c.projects.filter(function(p){var hay=[p.repo,p.name,p.description,p.role,p.language].concat(p.topics||[]).join(' ').toLowerCase();return(filter==='all'||filter===c.id)&&(!query||hay.indexOf(query)>=0);})});}).filter(function(c){return c.projects.length;}); var count=list.reduce(function(s,c){return s+c.projects.length;},0); document.querySelector('#empty-state').hidden=count>0; if(!count){groupRoot.innerHTML='';return;} groupRoot.innerHTML=list.map(function(c){var cards=c.projects.map(function(p,i){var signal=Number(p.weekly_stars||0)>0?'本周 +'+compact(p.weekly_stars)+' ★':Number(p.delta_stars||0)!==0?'采集以来 '+signed(p.delta_stars)+' ★':p.pushed_at&&reportTime-new Date(p.pushed_at).getTime()>=0&&reportTime-new Date(p.pushed_at).getTime()<86400000?'近 24 小时有更新':'持续跟踪';var neutral=Number(p.weekly_stars||0)===0;var desc=p.description||p.quick_summary||p.role||'打开项目分析查看详情。';var delta=Number(p.delta_stars||0)?' <b>'+esc(signed(p.delta_stars))+'</b>':'';var image=p.image?'<div class="project-card-image"><img src="'+esc(p.image)+'" alt="'+esc((p.name||p.repo)+' 项目文章图片')+'" loading="lazy" decoding="async"></div>':'';return '<article class="project-card" tabindex="0" role="button" data-repo="'+esc(p.repo)+'">'+image+'<div class="card-topline"><span class="rank-pill">'+String(i+1).padStart(2,'0')+'</span><span class="activity-pill'+(neutral?' neutral':'')+'">'+esc(signal)+'</span></div><h3 class="project-name">'+esc(p.repo)+'</h3><p class="project-role">'+esc(p.role||c.title_en)+'</p><p class="project-desc">'+esc(desc)+'</p><div class="card-bottom"><span class="card-stats"><span>★ <b>'+compact(p.stars)+'</b>'+delta+'</span><span>⑂ <b>'+compact(p.forks)+'</b></span></span><span class="language">'+esc(p.language||'—')+'</span><span class="deep-link">深度分析 ↗</span></div></article>';}).join('');return '<section class="category-group"><div class="category-header"><div><div class="category-title-wrap"><h3 class="category-title">'+esc(c.title)+'</h3><span class="category-title-en">'+esc(c.title_en||c.id)+'</span></div><div class="category-description">'+esc(c.description||'')+'</div></div><span class="category-count">'+c.projects.length+' PROJECTS</span></div><div class="project-grid">'+cards+'</div></section>';}).join(''); }
  function draw() { drawStats();drawNews();drawWeekly();drawProjects(); }
  function closeDialog() { if(!dialog.open)return; dialogRequest += 1; dialog.close(); var target=dialogReturnFocus; dialogReturnFocus=null; if(target&&document.contains(target)){window.setTimeout(function(){if(!dialog.open)target.focus();},0);} }
  async function openDocument(options) { var request=++dialogRequest; dialogReturnFocus=options.trigger||document.activeElement; document.querySelector('#dialog-title').textContent=options.title; document.querySelector('#dialog-category').textContent=options.category; document.querySelector('#dialog-meta').innerHTML=options.meta||''; var content=document.querySelector('#dialog-content'); content.innerHTML='<p>正在读取文档…</p>'; if(!dialog.open)dialog.showModal(); try{var r=await fetch(options.path,{cache:'no-store'});if(!r.ok)throw new Error();var md=await r.text();if(request!==dialogRequest)return;md=md.replace(/^---\s*\n[\s\S]*?\n---\s*\n/,'');if(window.marked&&window.DOMPurify){content.innerHTML=window.DOMPurify.sanitize(window.marked.parse(md));content.querySelectorAll('img').forEach(function(image){image.loading='lazy';image.decoding='async';});}else{content.innerHTML='<pre>'+esc(md)+'</pre>';}}catch(error){if(request!==dialogRequest)return;content.innerHTML='<h2>文档暂时无法读取</h2><p>'+esc(options.fallback||'请稍后重新打开。')+'</p>';}}
  async function openProject(repo) { var p=(report.projects||[]).find(function(x){return x.repo===repo;});if(!p)return;await openDocument({title:p.name||p.repo,category:(p.category_title||p.category||'PROJECT')+' · DEEP DIVE',meta:'<span class="meta-chip">★ '+compact(p.stars)+'</span><span class="meta-chip">⑂ '+compact(p.forks)+'</span><span class="meta-chip">'+esc(p.language||'—')+'</span><span class="meta-chip"><a href="https://github.com/'+encodeURIComponent(p.repo).replace(/%2F/g,'/')+'" target="_blank" rel="noreferrer">GitHub 源码 ↗</a></span>',path:'content/deep-dives/'+encodeURIComponent(p.deep_dive),fallback:p.description||''}); }
  async function openSummary() { await openDocument({title:'四个方向怎么连起来',category:'CROSS-CATEGORY MAP · SUMMARY',meta:'<span class="meta-chip">20 个项目</span><span class="meta-chip">AI · 智能代理 · 游戏制作 · 开发工具</span>',path:'content/summary.md',fallback:'汇总文档暂时无法读取。'}); }
  async function openResearch(card) { var item=dailyResearch.find(function(entry){return entry.document===card.dataset.researchDocument;});if(!item||!researchEdition)return;await openDocument({title:item.title,category:item.source+' · DAILY DEEP DIVE',meta:'<span class="meta-chip">'+esc(item.availability)+'</span><span class="meta-chip">'+researchDate(item.published_at)+'</span><span class="meta-chip"><a href="'+esc(item.url)+'" target="_blank" rel="noreferrer">一手来源 ↗</a></span>',path:'content/daily-research/'+researchEdition.date+'/'+encodeURIComponent(item.document),fallback:item.analysis}); }
  function renderHistory() { var root=document.querySelector('#history-list'); var visible=historyExpanded?historyReports:historyReports.slice(0,12); root.innerHTML=visible.map(function(x){var file=/^[\wT.Z-]+\.json$/.test(x.file||'')?x.file:'';var active=file===selectedHistoryFile;return '<button class="history-item'+(active?' active':'')+'" data-file="'+esc(file)+'" aria-pressed="'+String(active)+'"><strong>'+date(x.generated_at,{timeZone:'UTC'})+' UTC</strong><span>'+esc(x.label||'小时趋势报告')+'</span></button>';}).join('')||'<span class="muted">第一份小时报告刚刚生成。</span>'; if(historyLatest)historyLatest.hidden=!latestHistoryFile||selectedHistoryFile===latestHistoryFile; if(historyToggle){historyToggle.hidden=historyReports.length<=12;historyToggle.setAttribute('aria-expanded',String(historyExpanded));historyToggle.textContent=historyExpanded?'收起较早报告':'显示全部 '+historyReports.length+' 份';} }
  async function loadHistory(file) { var request=++historyRequest; try { var r=await fetch('data/reports/'+encodeURIComponent(file),{cache:'no-store'});if(!r.ok)throw new Error();var next=await r.json();if(request!==historyRequest)return null;report=next;selectedHistoryFile=file;if(historyStatus)historyStatus.textContent='';draw();renderHistory();return true;}catch(e){if(request!==historyRequest)return null;if(historyStatus)historyStatus.textContent='该历史报告暂时无法读取，请稍后重试。';return false;} }
  async function history() { try { var r=await fetch('data/reports-index.json',{cache:'no-store'});if(!r.ok)return;var d=await r.json();historyReports=d.reports||[];latestHistoryFile=d.latest_file||(historyReports[0]&&historyReports[0].file)||'';selectedHistoryFile=latestHistoryFile;renderHistory();}catch(e){} }
  function bind() { var summaryLink=document.querySelector('#summary-link'); applyTheme(currentTheme()); if(summaryLink)summaryLink.addEventListener('click',function(e){e.preventDefault();openSummary();}); if(themeToggle)themeToggle.addEventListener('click',function(){applyTheme(currentTheme()==='light'?'dark':'light');}); if(historyLatest)historyLatest.addEventListener('click',function(){loadHistory(latestHistoryFile);}); if(historyToggle)historyToggle.addEventListener('click',function(){historyExpanded=!historyExpanded;renderHistory();}); document.querySelectorAll('.filter-tab').forEach(function(b){b.addEventListener('click',function(){filter=b.dataset.filter;document.querySelectorAll('.filter-tab').forEach(function(t){var active=t===b;t.classList.toggle('active',active);t.setAttribute('aria-selected',String(active));});drawProjects();});});search.addEventListener('input',function(){query=search.value.trim().toLowerCase();drawProjects();});document.addEventListener('click',async function(e){var card=e.target.closest('.project-card');if(card){await openProject(card.dataset.repo);return;}var item=e.target.closest('.history-item');if(item&&item.dataset.file){var loaded=await loadHistory(item.dataset.file);if(loaded===false)item.title='该归档快照暂时无法读取';}});document.addEventListener('keydown',async function(e){if(e.key==='Escape'&&dialog.open){e.preventDefault();closeDialog();}if(e.key==='/'&&document.activeElement!==search&&!dialog.open){e.preventDefault();search.focus();}if((e.key==='Enter'||e.key===' ')&&e.target.matches('.project-card')){e.preventDefault();await openProject(e.target.dataset.repo);}});document.querySelector('#close-dialog').addEventListener('click',closeDialog);dialog.addEventListener('click',function(e){if(e.target===dialog)closeDialog();}); }
  document.addEventListener('click',function(e){var card=e.target.closest('.research-card');if(card)openResearch(card);});
  document.addEventListener('keydown',function(e){if((e.key==='Enter'||e.key===' ')&&e.target.matches('.research-card')){e.preventDefault();openResearch(e.target);}});
  async function init() { bind();var researchReady=initResearch();try{var r=await fetch('data/latest.json',{cache:'no-store'});if(!r.ok)throw new Error();report=await r.json();try{var imageResponse=await fetch('data/article-images.json',{cache:'no-store'});if(imageResponse.ok)articleImages=await imageResponse.json();}catch(e){}draw();await history();}catch(e){groupRoot.innerHTML='<div class="loading-card">暂时无法读取报告数据。若这是新部署，请检查 GitHub Actions 的首次更新任务。</div>';document.querySelector('#insight-text').textContent='公开数据更新失败；稍后请重新加载页面。';}await researchReady; }
  init();
})();
