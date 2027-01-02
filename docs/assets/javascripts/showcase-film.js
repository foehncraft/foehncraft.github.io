/* Landing page, films among the showcases: a film loads and plays only while
   it is on screen. Without JavaScript, or with prefers-reduced-motion, the
   picture and the play button stay. A film the visitor has paused stays paused. */
(function () {
  "use strict";
  var films = document.querySelectorAll("[data-craft-film]");
  if (!films.length || !("IntersectionObserver" in window)) return;
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

  films.forEach(function (film) {
    var visible = false;
    var stopped = false;
    film.addEventListener("pause", function () { if (visible) stopped = true; });
    film.addEventListener("play", function () { stopped = false; });
    new IntersectionObserver(function (entries) {
      visible = entries[entries.length - 1].intersectionRatio >= 0.4;
      if (!visible) film.pause();
      else if (!stopped) {
        var playing = film.play();
        if (playing && playing.catch) playing.catch(function () { /* autoplay refused: the button stays */ });
      }
    }, { threshold: [0, 0.4] }).observe(film);
  });
})();
