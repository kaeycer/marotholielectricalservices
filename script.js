(function(){
  "use strict";

  /* ---------- Footer year ---------- */
  var yearEl = document.getElementById('year');
  if(yearEl) yearEl.textContent = new Date().getFullYear();

  /* ---------- Mobile menu ---------- */
  var toggle = document.querySelector('.nav-toggle');
  var menu = document.getElementById('mobileMenu');
  if(toggle && menu){
    toggle.addEventListener('click', function(){
      var open = menu.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    menu.querySelectorAll('a').forEach(function(a){
      a.addEventListener('click', function(){
        menu.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
      });
    });
  }

  /* ---------- Reduced motion check ---------- */
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  var TOTAL_FRAMES = 121;
  var canvas = document.getElementById('heroCanvas');
  var ctx = canvas ? canvas.getContext('2d') : null;
  var loader = document.getElementById('heroLoader');
  var scrollCue = document.getElementById('scrollCue');
  var copyIn = document.querySelector('.hero-copy-in');
  var copyOut = document.querySelector('.hero-copy-out');
  var heroSection = document.getElementById('hero');
  var heroSpacer = document.getElementById('heroSpacer');

  function frameSrc(i){
    var n = String(i).padStart(3, '0');
    return '/assets/frames/frame_' + n + '.jpg';
  }

  if(reduceMotion){
    /* Static fallback: show the final frame, collapse the scroll distance, reveal closing copy. */
    if(heroSpacer) heroSpacer.style.height = '0px';
    if(scrollCue) scrollCue.style.display = 'none';
    if(copyIn) copyIn.style.display = 'none';
    if(copyOut){ copyOut.style.opacity = '1'; copyOut.style.transform = 'translateY(-50%)'; }
    if(canvas && ctx){
      var still = new Image();
      still.onload = function(){
        sizeCanvas();
        drawCover(still);
        if(loader) loader.classList.add('is-hidden');
      };
      still.src = frameSrc(TOTAL_FRAMES);
    }
    return;
  }

  var images = new Array(TOTAL_FRAMES + 1); // 1-indexed
  var loadedCount = 0;
  var ready = false;
  var currentFrame = -1;
  var dpr = Math.min(window.devicePixelRatio || 1, 2);

  function sizeCanvas(){
    if(!canvas) return;
    var w = window.innerWidth, h = window.innerHeight;
    canvas.width = Math.round(w * dpr);
    canvas.height = Math.round(h * dpr);
    canvas.style.width = w + 'px';
    canvas.style.height = h + 'px';
  }

  function drawCover(img){
    if(!ctx || !img || !img.width) return;
    var cw = canvas.width, ch = canvas.height;
    var scale = Math.max(cw / img.width, ch / img.height);
    var iw = img.width * scale, ih = img.height * scale;
    var ix = (cw - iw) / 2, iy = (ch - ih) / 2;
    ctx.clearRect(0, 0, cw, ch);
    ctx.drawImage(img, ix, iy, iw, ih);
  }

  function renderFrame(index){
    index = Math.max(1, Math.min(TOTAL_FRAMES, index));
    if(index === currentFrame) return;
    var img = images[index];
    if(img && img.width){
      drawCover(img);
      currentFrame = index;
    }
  }

  /* Preload: frame 1 first (paint immediately), then the rest in background. */
  function preload(){
    var first = new Image();
    first.onload = function(){
      images[1] = first;
      sizeCanvas();
      drawCover(first);
      currentFrame = 1;
      if(loader) loader.classList.add('is-hidden');
      loadRest();
    };
    first.src = frameSrc(1);
  }

  function loadRest(){
    for(var i = 2; i <= TOTAL_FRAMES; i++){
      (function(idx){
        var img = new Image();
        img.onload = function(){
          images[idx] = img;
          loadedCount++;
          if(loadedCount >= TOTAL_FRAMES - 1) ready = true;
        };
        img.src = frameSrc(idx);
      })(i);
    }
  }

  /* ---------- Scroll-driven progress ---------- */
  var ticking = false;

  function clamp(v, min, max){ return Math.max(min, Math.min(max, v)); }

  function setCopyState(progress){
    // Intro copy: visible 0 -> 0.10, fades out 0.10 -> 0.22
    var introOpacity = 1 - clamp((progress - 0.10) / 0.12, 0, 1);
    if(copyIn){
      copyIn.style.opacity = String(introOpacity);
      copyIn.style.transform = 'translateY(calc(-50% - ' + ((1 - introOpacity) * 18) + 'px))';
      copyIn.style.pointerEvents = introOpacity > 0.05 ? 'auto' : 'none';
    }
    // Closing copy: fades in 0.82 -> 0.94
    var outroOpacity = clamp((progress - 0.82) / 0.12, 0, 1);
    if(copyOut){
      copyOut.style.opacity = String(outroOpacity);
      copyOut.style.transform = 'translateY(calc(-50% + ' + ((1 - outroOpacity) * 18) + 'px))';
      copyOut.style.pointerEvents = outroOpacity > 0.4 ? 'auto' : 'none';
    }
    if(scrollCue){
      scrollCue.style.opacity = String(1 - clamp(progress / 0.06, 0, 1));
    }
  }

  function onScroll(){
    if(!heroSection) return;
    var rect = heroSection.getBoundingClientRect();
    var scrollable = heroSection.offsetHeight - window.innerHeight;
    var progress = scrollable > 0 ? clamp(-rect.top / scrollable, 0, 1) : 0;

    var frameIndex = Math.round(1 + progress * (TOTAL_FRAMES - 1));
    renderFrame(frameIndex);
    setCopyState(progress);
    ticking = false;
  }

  function requestTick(){
    if(!ticking){
      window.requestAnimationFrame(onScroll);
      ticking = true;
    }
  }

  window.addEventListener('scroll', requestTick, { passive: true });
  window.addEventListener('resize', function(){
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    sizeCanvas();
    if(images[currentFrame]) drawCover(images[currentFrame]);
  });

  sizeCanvas();
  preload();
  onScroll();

})();
