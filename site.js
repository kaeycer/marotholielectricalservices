(function(){
  "use strict";
  var y = document.getElementById('year'); if(y) y.textContent = new Date().getFullYear();
  var t = document.querySelector('.nav-toggle'), m = document.getElementById('mobileMenu');
  if(t && m){
    t.addEventListener('click', function(){ var o = m.classList.toggle('is-open'); t.setAttribute('aria-expanded', o ? 'true' : 'false'); });
    m.querySelectorAll('a').forEach(function(a){ a.addEventListener('click', function(){ m.classList.remove('is-open'); t.setAttribute('aria-expanded','false'); }); });
  }
})();
