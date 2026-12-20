(function () {
  var themeBtn = document.getElementById("themeBtn");
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      var cur = document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "light";
      var next = cur === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      try { localStorage.setItem("ama.theme", next); } catch (e) {}
    });
  }
  var menuBtn = document.getElementById("menuBtn");
  var sidebar = document.getElementById("sidebar");
  var backdrop = document.getElementById("drawerBackdrop");
  function setDrawer(open) {
    if (!sidebar || !backdrop || !menuBtn) return;
    sidebar.classList.toggle("open", open);
    backdrop.hidden = !open;
    menuBtn.setAttribute("aria-expanded", String(open));
  }
  if (menuBtn) menuBtn.addEventListener("click", function () { setDrawer(!sidebar.classList.contains("open")); });
  if (backdrop) backdrop.addEventListener("click", function () { setDrawer(false); });
  var input = document.getElementById("searchInput");
  var box = document.getElementById("searchResults");
  var lang = document.body.getAttribute("data-lang") || "en";
  var base = document.body.getAttribute("data-base") || "";
  var idxPromise = null;
  function loadIndex() {
    if (!idxPromise) {
      idxPromise = fetch(base + "/assets/search-" + lang + ".json")
        .then(function (r) { return r.json(); })
        .catch(function () { return []; });
    }
    return idxPromise;
  }
  function esc(s) {
    return s.replace(/[&<>"']/g, function (c) {
      return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c];
    });
  }
  if (input && box) {
    input.addEventListener("focus", loadIndex);
    input.addEventListener("input", function () {
      var q = input.value.trim().toLowerCase();
      if (!q) { box.hidden = true; box.innerHTML = ""; return; }
      loadIndex().then(function (items) {
        var hits = items.filter(function (it) {
          return it.title.toLowerCase().indexOf(q) !== -1 || it.snippet.toLowerCase().indexOf(q) !== -1;
        }).slice(0, 8);
        if (!hits.length) {
          box.innerHTML = '<div class="search-empty">' + (lang === "ko" ? "검색 결과가 없습니다." : "No matching pages.") + "</div>";
        } else {
          box.innerHTML = hits.map(function (h) {
            return '<a class="search-hit" href="' + h.url + '">' +
              '<div class="search-hit-kind">' + esc(h.kind) + '</div>' +
              '<div class="search-hit-title">' + esc(h.title) + '</div>' +
              '<div class="search-hit-snip">' + esc(h.snippet.slice(0, 95)) + '…</div></a>';
          }).join("");
        }
        box.hidden = false;
      });
    });
    document.addEventListener("click", function (ev) {
      if (!box.contains(ev.target) && ev.target !== input) box.hidden = true;
    });
  }
})();
