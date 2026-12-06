(function () {
  var toggle = document.querySelector('.toggle');
  var nav = document.querySelector('.nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      nav.classList.toggle('open');
    });
  }

  var form = document.getElementById('enquiry');
  if (!form) return;

  var lang = form.getAttribute('data-lang') || 'en';
  var labels = lang === 'zh'
    ? { name: '姓名', email: '邮箱', date: '出行日期', people: '人数', service: '想参加的项目', notes: '备注' }
    : { name: 'Name', email: 'Email', date: 'Date', people: 'People', service: 'Service', notes: 'Notes' };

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
})();
