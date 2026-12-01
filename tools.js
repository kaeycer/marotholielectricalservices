/* Quote builder and backup-power calculator.
   Nothing is sent anywhere: both just write a WhatsApp or email message
   that the customer sends themselves. */
(function(){
  "use strict";
  var WA = document.documentElement.getAttribute('data-wa');
  var MAIL = document.documentElement.getAttribute('data-mail');

  function openWA(text){ window.open('https://wa.me/' + WA + '?text=' + encodeURIComponent(text), '_blank', 'noopener'); }
  function mailto(subject, text){ return 'mailto:' + MAIL + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(text); }

  /* ---------- Chips: single-choice groups ---------- */
  function chipGroup(root){
    var chips = root.querySelectorAll('.chip');
    chips.forEach(function(c){
      c.addEventListener('click', function(){
        chips.forEach(function(o){ o.setAttribute('aria-checked', 'false'); });
        c.setAttribute('aria-checked', 'true');
        root.dispatchEvent(new Event('change', { bubbles: true }));
      });
    });
  }
  function chipValue(root){
    var on = root.querySelector('.chip[aria-checked="true"]');
    return on ? on.getAttribute('data-value') : '';
  }

  /* ---------- Quote builder ---------- */
  var qb = document.querySelector('[data-qb]');
  if(qb){
    var groups = qb.querySelectorAll('[data-group]');
    groups.forEach(chipGroup);
    var preset = new URLSearchParams(location.search).get('job');
    if(preset){
      var pc = qb.querySelector('[data-group="job"] .chip[data-value="' + preset.replace(/"/g, '') + '"]');
      if(pc) pc.click();
    }
    var preview = qb.querySelector('[data-preview]');
    var waBtn = qb.querySelector('[data-send-wa]');
    var mailBtn = qb.querySelector('[data-send-mail]');
    var hint = qb.querySelector('[data-hint]');

    function val(name){ var el = qb.querySelector('[name="' + name + '"]'); return el ? el.value.trim() : ''; }
    function build(){
      var g = {};
      groups.forEach(function(r){ g[r.getAttribute('data-group')] = chipValue(r); });
      var lines = ['Hi Junior, I\'d like a quote from Marotholi Electrical Services.', ''];
      if(g.job) lines.push('Job: ' + g.job);
      if(g.place) lines.push('Property: ' + g.place);
      var where = [val('town'), val('province')].filter(Boolean).join(', ');
      if(where) lines.push('Where: ' + where);
      if(g.when) lines.push('When: ' + g.when);
      if(val('details')) { lines.push(''); lines.push('Details: ' + val('details')); }
      var name = val('name');
      lines.push(''); lines.push('I can send photos if that helps.');
      if(name) lines.push('Thanks, ' + name);
      var ready = g.job && val('town');
      return { text: lines.join('\n'), ready: !!ready };
    }
    function update(){
      var m = build();
      preview.textContent = m.text;
      waBtn.disabled = !m.ready;
      mailBtn.setAttribute('aria-disabled', m.ready ? 'false' : 'true');
      mailBtn.href = m.ready ? mailto('Quote request', m.text) : '#';
      hint.textContent = m.ready ? 'Ready. Nothing is sent until you press send in WhatsApp or your email app.' : 'Pick the job and say where you are, and the message is ready to send.';
    }
    qb.addEventListener('change', update);
    qb.addEventListener('input', update);
    waBtn.addEventListener('click', function(){ var m = build(); if(m.ready) openWA(m.text); });
    mailBtn.addEventListener('click', function(e){ if(mailBtn.getAttribute('aria-disabled') === 'true') e.preventDefault(); });
    update();
  }

  /* ---------- Backup-power calculator ---------- */
  var calc = document.querySelector('[data-calc]');
  if(calc){
    var rows = calc.querySelectorAll('[data-item]');
    var hoursSel = calc.querySelector('[name="hours"]');
    var out = calc.querySelector('[data-result]');
    var sendBtn = calc.querySelector('[data-calc-wa]');
    var INVERTERS = [1, 1.5, 3, 5, 8, 10, 12, 16];

    function compute(){
      var running = 0, peak = 0, picked = [];
      rows.forEach(function(r){
        var n = parseInt(r.querySelector('input').value, 10) || 0;
        if(n <= 0) return;
        var w = parseFloat(r.getAttribute('data-w'));
        var surge = parseFloat(r.getAttribute('data-surge') || '0');
        running += w * n;
        peak = Math.max(peak, surge);
        picked.push(n + ' x ' + r.getAttribute('data-item'));
      });
      var hours = parseFloat(hoursSel.value);
      var load = running + peak;                       // worst case: everything on plus one motor starting
      var kw = load * 1.25 / 1000;                     // 25% headroom
      var inv = INVERTERS.find(function(s){ return s >= kw; }) || null;
      var kwh = running * hours / 1000 / 0.8;          // batteries kept above 20% charge
      return { running: running, inv: inv, kwh: kwh, hours: hours, picked: picked };
    }
    function fmt(x){ return (Math.ceil(x * 10) / 10).toFixed(1); }
    function update(){
      var r = compute();
      if(!r.picked.length){
        out.innerHTML = '<p class="calc-empty">Add what you want to keep on during an outage.</p>';
        sendBtn.disabled = true; return;
      }
      out.innerHTML =
        '<div class="calc-figs">' +
        '<div><span class="calc-num">' + Math.round(r.running) + ' W</span><span class="calc-lbl">running load</span></div>' +
        '<div><span class="calc-num">' + (r.inv ? r.inv + ' kVA' : '16 kVA+') + '</span><span class="calc-lbl">inverter, roughly</span></div>' +
        '<div><span class="calc-num">' + fmt(r.kwh) + ' kWh</span><span class="calc-lbl">battery for ' + r.hours + ' h</span></div>' +
        '</div><p class="calc-note">A rough starting point from typical appliance figures. Junior confirms the real size on site.</p>';
      sendBtn.disabled = false;
    }
    calc.addEventListener('input', update);
    calc.addEventListener('change', update);
    calc.querySelectorAll('[data-step]').forEach(function(b){
      b.addEventListener('click', function(){
        var input = b.parentNode.querySelector('input');
        var v = (parseInt(input.value, 10) || 0) + parseInt(b.getAttribute('data-step'), 10);
        input.value = Math.max(0, Math.min(30, v));
        update();
      });
    });
    sendBtn.addEventListener('click', function(){
      var r = compute(); if(!r.picked.length) return;
      openWA('Hi Junior, I used the backup power calculator on your website.\n\nI want to keep on: ' + r.picked.join(', ') +
        '\nFor about ' + r.hours + ' hours\n\nEstimate: ' + Math.round(r.running) + ' W running, ' + (r.inv ? r.inv + ' kVA' : '16 kVA+') +
        ' inverter, ' + fmt(r.kwh) + ' kWh battery.\n\nCan you quote me? My area is: ');
    });
    update();
  }
})();
