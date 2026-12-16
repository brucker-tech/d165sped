/* D165 Special Education embed helper for Edlio pages.
   Usage in an Edlio Content block (source view):
     <iframe class="d165sped-frame" src="https://sped.marengo165.org/index.html" title="Special Education" style="width:100%;height:2600px;border:0;display:block" loading="lazy"></iframe>
     <script src="https://sped.marengo165.org/assets/embed.js"></script>
   Resizes each Special Education iframe to its content height so visitors never scroll inside a box. */
(function () {
  if (window.__d165spedEmbed) return; window.__d165spedEmbed = true;
  var ORIGINS = ['https://sped.marengo165.org', 'https://brucker-tech.github.io'];
  window.addEventListener('message', function (e) {
    if (ORIGINS.indexOf(e.origin) < 0 || !e.data || !e.data.d165sped) return;
    var frames = document.querySelectorAll('iframe');
    for (var i = 0; i < frames.length; i++) {
      if (frames[i].contentWindow !== e.source) continue;
      if (e.data.d165sped === 'nav') {
        var f = frames[i];
        if (f.dataset.loaded && f.getBoundingClientRect().top < 0) f.scrollIntoView({ behavior: 'smooth', block: 'start' });
        f.dataset.loaded = '1';
      } else if (e.data.d165sped === 'height') {
        var h = Math.max(400, Math.min(20000, Math.round(+e.data.height || 0)));
        frames[i].style.height = h + 'px';
        frames[i].setAttribute('scrolling', 'no');
      }
    }
  });
})();
