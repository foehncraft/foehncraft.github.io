/* Landing page, chat demo under the hero: a chat types one sentence, the steps tick off, and only when
   the chat and its tools are done does the result video fade in and play. Starts when it scrolls into view and loops while it is on screen.
   Without JavaScript, or with prefers-reduced-motion, the template already
   shows the finished chat and the last frame, so nothing happens here. */
(function () {
  "use strict";
  var demo = document.querySelector("[data-craft-demo]");
  if (!demo) return;
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

  var prompt = demo.querySelector(".craft-demo__prompt");
  var steps = Array.prototype.slice.call(demo.querySelectorAll(".craft-demo__steps li"));
  var video = demo.querySelector("video");
  var text = prompt.getAttribute("data-text") || prompt.textContent;
  var visible = false;
  var wake = null;

  // The full sentence stays for screen readers; only the typed copy is shown.
  prompt.setAttribute("aria-label", text);
  video.poster = video.getAttribute("data-start");
  demo.classList.add("is-live");

  function sleep(ms) {
    return new Promise(function (done) { setTimeout(done, ms); });
  }
  // Waits (without spending time) while the demo is scrolled away or the tab hidden.
  function onScreen() {
    if (visible && !document.hidden) return Promise.resolve();
    return new Promise(function (done) { wake = done; });
  }
  function check() {
    if (visible && !document.hidden && wake) { var w = wake; wake = null; w(); }
  }
  if (!("IntersectionObserver" in window)) visible = true;
  else {
    new IntersectionObserver(function (e) {
      visible = e[0].intersectionRatio >= 0.3;
      if (!visible) video.pause();
      check();
    }, { threshold: [0, 0.3] }).observe(demo);
  }
  document.addEventListener("visibilitychange", check);

  function reset() {
    prompt.textContent = "";
    steps.forEach(function (li) { li.className = ""; });
    demo.classList.remove("is-result", "is-fading");
    video.pause();
    try { video.currentTime = 0; } catch (e) { /* not loaded yet */ }
  }

  function playToEnd() {
    return new Promise(function (done) {
      var finished = false;
      function end() {
        if (finished) return;
        finished = true;
        video.removeEventListener("ended", end);
        done();
      }
      video.addEventListener("ended", end);
      var p = video.play();
      if (p && p.catch) p.catch(function () { setTimeout(end, 4000); });
      // safety net if the video stalls
      setTimeout(end, ((video.duration || 6) + 3) * 1000);
    });
  }

  async function loop() {
    for (;;) {
      reset();
      await onScreen();
      await sleep(900);
      for (var i = 1; i <= text.length; i++) {
        await onScreen();
        prompt.textContent = text.slice(0, i);
        var ch = text.charAt(i - 1);
        await sleep(ch === "," || ch === ")" ? 380 : 48 + Math.random() * 34);
      }
      await sleep(900);
      for (var k = 0; k < steps.length; k++) {
        await onScreen();
        steps[k].className = "is-busy";
        await sleep(k === steps.length - 2 ? 2000 : 1100);
        steps[k].className = "is-done";
      }
      await sleep(900);
      await onScreen();
      demo.classList.add("is-result");
      await playToEnd();
      await sleep(2600);
      demo.classList.add("is-fading");
      await sleep(700);
    }
  }
  loop();
})();
