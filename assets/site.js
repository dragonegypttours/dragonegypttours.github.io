(function () {
  var toggle = document.querySelector('.toggle');
  var nav = document.querySelector('.nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      nav.classList.toggle('open');
    });
  }

  function ping() {
    try { if (navigator.sendBeacon) { navigator.sendBeacon('/go/wx'); } else { fetch('/go/wx', { method: 'POST', keepalive: true }); } } catch (e) {}
  }
  function toast(msg) {
    var t = document.getElementById('copy-toast');
    if (!t) {
      t = document.createElement('div');
      t.id = 'copy-toast';
      t.style.cssText = 'position:fixed;left:50%;bottom:32px;transform:translateX(-50%);background:rgba(20,20,20,.92);color:#fff;padding:10px 18px;border-radius:999px;font-size:15px;line-height:1.3;z-index:9999;opacity:0;transition:opacity .25s;pointer-events:none;max-width:90vw;text-align:center';
      document.body.appendChild(t);
    }
    t.textContent = msg;
    t.style.opacity = '1';
    clearTimeout(t._h);
    t._h = setTimeout(function () { t.style.opacity = '0'; }, 2600);
  }
  function copyText(v, done) {
    if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(v).then(done, done); }
    else {
      var ta = document.createElement('textarea'); ta.value = v; document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); } catch (e) {} document.body.removeChild(ta); done();
    }
  }

  var copiers = document.querySelectorAll('[data-copy]');
  Array.prototype.forEach.call(copiers, function (el) {
    el.addEventListener('click', function () {
      var v = el.getAttribute('data-copy'), old = el.textContent;
      var done = function () { el.textContent = '已复制微信号 ' + v; setTimeout(function () { el.textContent = old; }, 2200); };
      ping();
      copyText(v, function () { done(); toast('已复制，请在微信中添加'); });
    });
  });

  var isZh = (document.documentElement.getAttribute('lang') || '').indexOf('zh') === 0;
  var ids = document.querySelectorAll('.sel');
  Array.prototype.forEach.call(ids, function (el) {
    var v = (el.textContent || '').trim();
    if (v !== 'F1108442475' || el.getAttribute('data-copy-added')) return;
    el.setAttribute('data-copy-added', '1');
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'copy-mini';
    b.style.cssText = 'margin-left:8px;padding:2px 10px;font:inherit;font-size:.85em;cursor:pointer;border:1px solid currentColor;border-radius:999px;background:transparent;color:inherit';
    var label = isZh ? '复制' : 'Copy';
    b.textContent = label;
    b.addEventListener('click', function () {
      ping();
      copyText(v, function () {
        b.textContent = isZh ? '已复制' : 'Copied';
        setTimeout(function () { b.textContent = label; }, 2200);
        toast(isZh ? '已复制，请在微信中添加' : 'Copied. Add me on WeChat: F1108442475');
      });
    });
    el.parentNode.insertBefore(b, el.nextSibling);
  });

  var form = document.getElementById('enquiry');
  if (!form) return;

  var lang = form.getAttribute('data-lang') || 'en';
  var labels = lang === 'zh'
    ? { name: '姓名', email: '邮箱', date: '出行日期', people: '人数', service: '想参加的项目', hotel: '酒店', notes: '备注' }
    : { name: 'Name', email: 'Email', date: 'Date', people: 'People', service: 'Service', hotel: 'Hotel', notes: 'Notes' };

  function val(id) {
    var el = document.getElementById(id);
    return el ? String(el.value || '').trim() : '';
  }

  function body() {
    var lines = [
      labels.name + ': ' + val('name'),
      labels.email + ': ' + val('email'),
      labels.date + ': ' + val('date'),
      labels.people + ': ' + val('people'),
      labels.service + ': ' + val('service')
    ];
    var hotel = val('hotel');
    if (hotel) lines.push(labels.hotel + ': ' + hotel);
    var notes = val('message');
    if (notes) lines.push(labels.notes + ': ' + notes);
    return lines.join('\n');
  }

  function subject() {
    var svc = val('service');
    var base = lang === 'zh' ? '行程咨询' : 'Tour enquiry';
    return svc ? base + ' - ' + svc : base;
  }

  function ready() {
    if (form.checkValidity()) return true;
    form.reportValidity();
    return false;
  }

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    if (!ready()) return;
    window.location.href = 'mailto:dragonegypt.tours@gmail.com'
      + '?subject=' + encodeURIComponent(subject())
      + '&body=' + encodeURIComponent(body());
  });

  var wa = document.getElementById('wa-send');
  if (wa) {
    wa.addEventListener('click', function (ev) {
      ev.preventDefault();
      if (!ready()) return;
      window.open('https://wa.me/201092015849?text=' + encodeURIComponent(body()), '_blank');
    });
  }

  var abuSimbel = (function () {
    var sel = document.getElementById('service');
    if (!sel) return;
    var f = sel.form || document.getElementById('enquiry');
    var zh = f && f.getAttribute('data-lang') === 'zh';
    var v = zh ? '阿布辛贝一日游' : 'Abu Simbel day trip';
    for (var i = 0; i < sel.options.length; i++) { if (sel.options[i].value === v) return; }
    var o = document.createElement('option');
    o.value = v; o.textContent = v;
    sel.appendChild(o);
  })();
})();
