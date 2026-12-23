(function(){
  var QS = window.QUIZ || [];
  if(!QS.length){ var qs=document.getElementById('quiz'); if(qs) qs.style.display='none'; return; }
  var letters = ['أ','ب','ج','د'];
  var list = document.getElementById('qlist');
  var cnt = document.getElementById('cnt');
  var res = document.getElementById('result');
  var ring = document.getElementById('ring');
  var scoreEl = document.getElementById('score');
  var rTitle = document.getElementById('rTitle');
  var rText = document.getElementById('rText');
  var answered = 0, correct = 0;

  function shuffled(n, seedText){
    var seed = 0, i;
    for(i = 0; i < seedText.length; i++){ seed = (seed * 31 + seedText.charCodeAt(i)) % 100000; }
    var a = [], j, t;
    for(i = 0; i < n; i++) a.push(i);
    for(i = n - 1; i > 0; i--){
      seed = (seed * 1103515245 + 12345) % 2147483648;
      j = seed % (i + 1);
      t = a[i]; a[i] = a[j]; a[j] = t;
    }
    // keep the correct answer off the first slot half the time is automatic; just return
    return a;
  }

  function render(){
    list.innerHTML = '';
    answered = 0; correct = 0;
    cnt.textContent = '0 من ' + QS.length;
    res.classList.remove('show');
    QS.forEach(function(item, qi){
      var q = document.createElement('div');
      q.className = 'q';
      q.setAttribute('data-i', qi);
      var h = document.createElement('div');
      h.className = 'qh';
      h.innerHTML = '<span class="qn">' + (qi+1) + '</span><span>' + item.q + '</span>';
      q.appendChild(h);
      var opts = document.createElement('div');
      opts.className = 'opts';
      var order = shuffled(item.o.length, (document.title || '') + '|' + qi + '|' + item.q);
      order.forEach(function(oi, di){
        var txt = item.o[oi];
        var b = document.createElement('button');
        b.className = 'opt';
        b.type = 'button';
        b.setAttribute('data-correct', oi === item.c ? '1' : '0');
        b.innerHTML = '<span class="l">' + letters[di] + '</span><span>' + txt + '</span>';
        b.addEventListener('click', function(){ pick(q, item, b, opts); });
        opts.appendChild(b);
      });
      q.appendChild(opts);
      var fb = document.createElement('div');
      fb.className = 'fb';
      q.appendChild(fb);
      list.appendChild(q);
    });
  }

  function pick(q, item, btn, opts){
    if(q.getAttribute('data-done')) return;
    q.setAttribute('data-done', '1');
    var ok = btn.getAttribute('data-correct') === '1';
    Array.prototype.forEach.call(opts.children, function(b){
      b.disabled = true;
      if(b.getAttribute('data-correct') === '1') b.classList.add('correct');
      else if(b === btn) b.classList.add('wrong');
    });
    var fb = q.querySelector('.fb');
    fb.className = 'fb show ' + (ok ? 'good' : 'err');
    fb.innerHTML = (ok ? '<b>صح.</b> ' : '<b>مش صح.</b> ') + (item.eq ? '<span class="fb-eq">' + item.eq + '</span>' : '') + item.e;
    answered++;
    if(ok) correct++;
    cnt.textContent = answered + ' من ' + QS.length;
    if(answered === QS.length) finish();
  }

  function finish(){
    var pct = correct / QS.length;
    scoreEl.textContent = correct + '/' + QS.length;
    ring.style.background = 'conic-gradient(var(--teal) ' + (pct*360) + 'deg, #dbe7ef 0deg)';
    if(pct === 1){ rTitle.textContent = 'كل الإجابات صح'; rText.textContent = 'الدرس ده تمام. جرّب الدرس اللي بعده لما ينزل.'; }
    else if(pct >= 0.6){ rTitle.textContent = 'كويس، بس لسه فيه مراجعة'; rText.textContent = 'راجع الشرح تاني وخصوصًا الأسئلة اللي غلطت فيها، وبعدين أعد المحاولة.'; }
    else { rTitle.textContent = 'محتاج ترجع للشرح'; rText.textContent = 'اقرا الشرح واسمع الصوت مرة كمان، وركز على القوانين والوحدات، وبعدين أعد المحاولة.'; }
    res.classList.add('show');
    res.scrollIntoView({behavior:'smooth', block:'center'});
  }

  document.getElementById('again').addEventListener('click', function(){
    render();
    document.getElementById('quiz').scrollIntoView({behavior:'smooth', block:'start'});
  });
  document.getElementById('review').addEventListener('click', function(){
    var art = document.querySelector('article') || document.querySelector('main');
    if(art) art.scrollIntoView({behavior:'smooth', block:'start'});
  });

  render();
})();
