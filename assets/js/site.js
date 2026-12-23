/* Sương — small, dependency-free behaviour for every page. */
(function () {
  "use strict";

  var doc = document.documentElement;
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- opening hours (Toronto time) ---------- */
  // 0 = Sunday. Times are minutes after midnight. null = closed.
  var HOURS = {
    0: [9 * 60, 16 * 60],
    1: null,
    2: [7 * 60 + 30, 17 * 60],
    3: [7 * 60 + 30, 17 * 60],
    4: [7 * 60 + 30, 17 * 60],
    5: [7 * 60 + 30, 17 * 60],
    6: [8 * 60 + 30, 17 * 60]
  };
  var DAY_NAMES = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];

  function torontoNow() {
    try {
      var parts = new Intl.DateTimeFormat("en-CA", {
        timeZone: "America/Toronto", weekday: "short", hour: "numeric", minute: "numeric", hourCycle: "h23"
      }).formatToParts(new Date());
      var map = {};
      parts.forEach(function (p) { map[p.type] = p.value; });
      var day = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].indexOf(map.weekday);
      return { day: day, minutes: parseInt(map.hour, 10) * 60 + parseInt(map.minute, 10) };
    } catch (e) {
      var d = new Date();
      return { day: d.getDay(), minutes: d.getHours() * 60 + d.getMinutes() };
    }
  }

  function fmt(mins) {
    var h = Math.floor(mins / 60), m = mins % 60;
    var suffix = h >= 12 ? "pm" : "am";
    var h12 = h % 12 === 0 ? 12 : h % 12;
    return h12 + (m ? ":" + (m < 10 ? "0" : "") + m : "") + suffix;
  }

  function nextOpening(now) {
    for (var i = 0; i < 7; i++) {
      var d = (now.day + i) % 7;
      var h = HOURS[d];
      if (!h) continue;
      if (i === 0 && now.minutes >= h[0]) continue;
      var when = i === 0 ? "today" : i === 1 ? "tomorrow" : DAY_NAMES[d];
      return "Opens " + when + " at " + fmt(h[0]);
    }
    return "Closed";
  }

  function statusText() {
    var now = torontoNow();
    var h = HOURS[now.day];
    if (h && now.minutes >= h[0] && now.minutes < h[1]) {
      var left = h[1] - now.minutes;
      if (left <= 45) return { open: true, text: "Open, closing soon (" + fmt(h[1]) + ")" };
      return { open: true, text: "Open now until " + fmt(h[1]) };
    }
    return { open: false, text: nextOpening(now) };
  }

  function paintStatus() {
    var s = statusText();
    document.querySelectorAll("[data-status]").forEach(function (el) {
      el.classList.toggle("is-open", s.open);
      var t = el.querySelector("[data-status-text]");
      if (t) t.textContent = s.text;
    });
    var today = torontoNow().day;
    document.querySelectorAll("[data-day]").forEach(function (row) {
      row.classList.toggle("is-today", parseInt(row.getAttribute("data-day"), 10) === today);
    });
  }
  paintStatus();
  setInterval(paintStatus, 60 * 1000);

  /* ---------- header ---------- */
  var header = document.querySelector(".site-header");
  function onScroll() {
    if (header) header.classList.toggle("is-scrolled", window.scrollY > 8);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- mobile menu ---------- */
  var toggle = document.querySelector(".menu-toggle");
  var sheet = document.getElementById("sheet");
  function setMenu(open) {
    doc.classList.toggle("menu-open", open);
    if (toggle) {
      toggle.setAttribute("aria-expanded", String(open));
      toggle.querySelector("[data-label]").textContent = open ? "Close" : "Menu";
    }
    if (sheet) sheet.setAttribute("aria-hidden", String(!open));
    if (open && sheet) {
      var first = sheet.querySelector("a");
      if (first) setTimeout(function () { first.focus(); }, 50);
    }
  }
  if (toggle) {
    toggle.addEventListener("click", function () {
      setMenu(!doc.classList.contains("menu-open"));
    });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && doc.classList.contains("menu-open")) {
      setMenu(false);
      if (toggle) toggle.focus();
    }
  });
  if (sheet) {
    sheet.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () { setMenu(false); });
    });
  }

  /* ---------- reveal on scroll ---------- */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-in");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("is-in"); });
  }

  /* ---------- phin timer on the home page ---------- */
  var timer = document.querySelector("[data-phin-timer]");
  if (timer) {
    var total = 4 * 60, left = total;
    var render = function () {
      if (left <= 0) {
        timer.textContent = "ready, stir it";
        left = total + 6; // short pause, then start again
        return;
      }
      if (left > total) { left--; return; }
      var m = Math.floor(left / 60), s = left % 60;
      timer.textContent = m + ":" + (s < 10 ? "0" : "") + s;
      left--;
    };
    render();
    if (!reduceMotion) setInterval(render, 1000);
  }

  /* ---------- menu page: highlight the section you're reading ---------- */
  var tabs = document.querySelectorAll(".menu-tabs a");
  if (tabs.length && "IntersectionObserver" in window) {
    var byId = {};
    tabs.forEach(function (t) { byId[t.getAttribute("href").slice(1)] = t; });
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        tabs.forEach(function (t) { t.classList.remove("is-active"); });
        var tab = byId[entry.target.id];
        if (tab) {
          tab.classList.add("is-active");
          var bar = tab.parentElement;
          bar.scrollTo({ left: tab.offsetLeft - 20, behavior: reduceMotion ? "auto" : "smooth" });
        }
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    document.querySelectorAll(".menu-section").forEach(function (s) { spy.observe(s); });
    var firstSection = document.querySelector(".menu-section");
    window.addEventListener("scroll", function () {
      if (firstSection && window.scrollY < firstSection.offsetTop - 200) {
        tabs.forEach(function (t, i) { t.classList.toggle("is-active", i === 0); });
      }
    }, { passive: true });
  }

  /* ---------- forms (demo: nothing is sent) ---------- */
  document.querySelectorAll("form[data-demo]").forEach(function (form) {
    var wrap = form.closest("[data-form-wrap]");
    form.setAttribute("novalidate", "");

    function check(field) {
      var input = field.querySelector("input, select, textarea");
      if (!input) return true;
      var ok = input.checkValidity();
      field.classList.toggle("has-error", !ok);
      return ok;
    }

    form.querySelectorAll(".field").forEach(function (field) {
      var input = field.querySelector("input, select, textarea");
      if (!input) return;
      input.addEventListener("blur", function () { if (input.value) check(field); });
      input.addEventListener("input", function () { if (field.classList.contains("has-error")) check(field); });
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var firstBad = null;
      form.querySelectorAll(".field").forEach(function (field) {
        if (!check(field) && !firstBad) firstBad = field;
      });
      if (firstBad) {
        firstBad.querySelector("input, select, textarea").focus();
        return;
      }
      var name = form.querySelector("[name=name]");
      var who = wrap.querySelector("[data-name]");
      if (name && who) who.textContent = name.value.trim().split(" ")[0];
      wrap.classList.add("is-sent");
      var done = wrap.querySelector(".form-done");
      if (done) { done.setAttribute("tabindex", "-1"); done.focus(); }
    });
  });

  /* min date for date pickers = tomorrow + 1 (48h notice) */
  document.querySelectorAll("input[type=date][data-min-days]").forEach(function (input) {
    var d = new Date();
    d.setDate(d.getDate() + parseInt(input.getAttribute("data-min-days"), 10));
    input.min = d.toISOString().slice(0, 10);
  });

  /* an email address copies itself: a mailto link on a computer only asks which app to open */
  document.querySelectorAll("[data-copy]").forEach(function (button) {
    var text = button.getAttribute("data-copy");
    var label = button.querySelector("i");
    var timer;
    function done(ok) {
      if (!ok) {
        window.getSelection().selectAllChildren(button.querySelector("span"));
        return;
      }
      label.textContent = "Copied";
      button.classList.add("is-copied");
      clearTimeout(timer);
      timer = setTimeout(function () {
        button.classList.remove("is-copied");
        label.textContent = "";
      }, 1900);
    }
    function byHand() {
      var area = document.createElement("textarea");
      area.value = text;
      area.readOnly = true;
      area.style.cssText = "position:fixed;top:0;opacity:0;font-size:16px";
      document.body.appendChild(area);
      area.select();
      var ok = false;
      try { ok = document.execCommand("copy"); } catch (err) { ok = false; }
      area.remove();
      done(ok);
    }
    button.addEventListener("click", function () {
      if (!navigator.clipboard) { byHand(); return; }
      navigator.clipboard.writeText(text).then(function () { done(true); }, byHand);
    });
  });

  var year = document.querySelector("[data-year]");
  if (year) year.textContent = new Date().getFullYear();
})();
