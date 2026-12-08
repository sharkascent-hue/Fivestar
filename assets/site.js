(function(){
  var body=document.body;
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // hero slideshow
  var slides=document.querySelectorAll('.slide');
  if(slides.length>1&&!reduce){
    var si=0;
    setInterval(function(){if(document.hidden)return; slides[si].classList.remove('on'); si=(si+1)%slides.length; slides[si].classList.add('on')},5500);
  }

  // header shadow
  var header=document.getElementById('top');
  function onScroll(){header.classList.toggle('scrolled',window.scrollY>30)}
  window.addEventListener('scroll',onScroll,{passive:true}); onScroll();

  // mobile nav + services dropdown
  var burger=document.querySelector('.burger');
  function closeNav(){body.classList.remove('nav-open');burger.setAttribute('aria-expanded','false');burger.setAttribute('aria-label','Open menu')}
  burger.addEventListener('click',function(){
    var open=body.classList.toggle('nav-open'); burger.setAttribute('aria-expanded',open); burger.setAttribute('aria-label',open?'Close menu':'Open menu');
  });
  document.querySelectorAll('.menu a').forEach(function(a){a.addEventListener('click',closeNav)});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')closeNav()});
  window.addEventListener('resize',function(){if(window.innerWidth>900)closeNav()});
  var dd=document.querySelector('.has-dd'), ddBtn=document.querySelector('.dd-btn');
  if(ddBtn) ddBtn.addEventListener('click',function(){var o=dd.classList.toggle('open'); ddBtn.setAttribute('aria-expanded',o)});

  // reveal on scroll
  var els=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window&&!reduce){
    var io=new IntersectionObserver(function(entries){
      entries.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}});
    },{threshold:.1,rootMargin:'0px 0px -30px 0px'});
    els.forEach(function(el){io.observe(el)});
  } else els.forEach(function(el){el.classList.add('in')});
  // safety net: never leave content hidden (e.g. if the observer misses an element)
  setTimeout(function(){els.forEach(function(el){if(el.getBoundingClientRect().top<window.innerHeight*1.5)el.classList.add('in')})},2500);
  window.addEventListener('load',function(){setTimeout(function(){document.querySelectorAll('.reveal:not(.in)').forEach(function(el){if(el.getBoundingClientRect().bottom<window.innerHeight)el.classList.add('in')})},300)});

  // gallery filter
  document.querySelectorAll('[data-filter]').forEach(function(bar){
    var tabs=bar.querySelectorAll('.tab'), items=document.querySelectorAll(bar.dataset.filter);
    tabs.forEach(function(t){t.addEventListener('click',function(){
      tabs.forEach(function(x){x.classList.remove('active')}); t.classList.add('active');
      items.forEach(function(c){var show=t.dataset.f==='all'||c.dataset.c===t.dataset.f; c.classList.toggle('hide',!show); if(show)c.classList.add('in')});
    })});
  });

  // lightbox
  var lb=document.getElementById('lb');
  if(lb){
    var gItems=[].slice.call(document.querySelectorAll('.gal-item'));
    var lbImg=lb.querySelector('img'), lbCap=lb.querySelector('p'), cur=0;
    function vis(){return gItems.filter(function(g){return !g.classList.contains('hide')})}
    function show(i){var v=vis(); cur=(i+v.length)%v.length; var im=v[cur].querySelector('img'); lbImg.src=im.src; lbImg.alt=im.alt; lbCap.textContent=im.alt}
    function openLb(g){lb.classList.add('open'); body.style.overflow='hidden'; show(vis().indexOf(g)); lb.querySelector('.x').focus()}
    function closeLb(){lb.classList.remove('open'); body.style.overflow=''}
    gItems.forEach(function(g){
      g.addEventListener('click',function(){openLb(g)});
      g.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();openLb(g)}});
    });
    lb.querySelector('.x').onclick=closeLb;
    lb.querySelector('.pv').onclick=function(){show(cur-1)};
    lb.querySelector('.nx').onclick=function(){show(cur+1)};
    lb.addEventListener('click',function(e){if(e.target===lb)closeLb()});
    document.addEventListener('keydown',function(e){if(!lb.classList.contains('open'))return; if(e.key==='Escape')closeLb(); if(e.key==='ArrowLeft')show(cur-1); if(e.key==='ArrowRight')show(cur+1)});
    var tx=0; lb.addEventListener('touchstart',function(e){tx=e.touches[0].clientX},{passive:true});
    lb.addEventListener('touchend',function(e){var d=e.changedTouches[0].clientX-tx; if(Math.abs(d)>50)show(cur+(d<0?1:-1))});
  }

  // quote forms: Web3Forms, with WhatsApp as an alternative
  document.querySelectorAll('.qform').forEach(function(form){
    var status=form.querySelector('.form-status'), btn=form.querySelector('button[type=submit]');
    function details(){
      var d=new FormData(form);
      var ph=(d.get('phone')||'').trim(); if(ph&&!/^(\+|00)/.test(ph)) ph='+353 '+ph.replace(/^0/,'');
      return {name:d.get('name')||'',phone:ph,email:d.get('email')||'',area:d.get('area')||'',service:d.get('service')||'',msg:d.get('msg')||''};
    }
    function asText(x){return 'Name: '+x.name+'\nPhone: '+x.phone+(x.email?'\nEmail: '+x.email:'')+'\nArea: '+x.area+'\nService: '+x.service+(x.msg?'\n\n'+x.msg:'')}
    function say(type,h){status.className='form-status full '+type; status.innerHTML=h}
    form.addEventListener('submit',function(e){
      e.preventDefault();
      var x=details(), subject='Roofing quote request: '+x.service+' ('+x.name+')', key=form.dataset.key;
      if(form.querySelector('[name=botcheck]').checked){form.reset(); say('ok','Thanks! Your enquiry has been sent.'); return;}
      btn.disabled=true; say('sending','Sending your enquiry…');
      var payload={access_key:key,subject:subject,from_name:'Outer City Roofing website',name:x.name,phone:x.phone,area:x.area,service:x.service,message:x.msg};
      if(x.email) payload.email=x.email;
      fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(payload)})
      .then(function(res){return res.text().then(function(t){var j;try{j=JSON.parse(t)}catch(_){j={success:false,message:'HTTP '+res.status}}return j})})
      .then(function(j){
        if(!j.success) throw new Error(j.message||'Unknown error');
        form.reset(); say('ok','<b>Thanks, '+x.name.replace(/[<>&]/g,'')+'!</b> Your enquiry has been sent. We\'ll be in touch soon.');
      })
      .catch(function(err){
        say('err','Sorry, that didn\'t send. Please call <a href="tel:+353851184881">085 118 4881</a> or use WhatsApp below.<small class="err-detail">('+String(err&&err.message||err).replace(/[<>&]/g,'')+')</small>');
      })
      .then(function(){btn.disabled=false});
    });
    form.querySelector('.wa-send').addEventListener('click',function(){
      window.open('https://wa.me/353851184881?text='+encodeURIComponent('Hi Outer City Roofing, I\'d like a quote.\n\n'+asText(details())),'_blank','noopener');
    });
  });

  var yr=document.getElementById('yr'); if(yr) yr.textContent=new Date().getFullYear();
})();
