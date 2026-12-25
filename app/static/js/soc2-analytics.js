(() => {
  const endpoint = document.currentScript.dataset.counter;
  const root = "/fantasy-lifepath/";
  const key = "fantasy-lifepath:skip-analytics";
  const skip = document.getElementById("skip-analytics");
  const status = document.getElementById("analytics-status");

  function allowed() {
    return location.origin === "https://taikkuus.github.io" &&
      !navigator.webdriver && !navigator.globalPrivacyControl &&
      navigator.doNotTrack !== "1" && window.doNotTrack !== "1";
  }

  function refresh() {
    try {
      skip.checked = !allowed() || localStorage.getItem(key) === "1";
      skip.disabled = !allowed();
      status.textContent = skip.checked ? "Analytics off" : "Analytics enabled";
    } catch {
      disable();
    }
  }

  function disable() {
    skip.checked = skip.disabled = true;
    status.textContent = "Analytics off. This browser could not store your preference.";
  }

  skip.addEventListener("change", () => {
    try {
      localStorage.setItem(key, skip.checked ? "1" : "0");
      refresh();
    } catch {
      disable();
    }
  });
  window.addEventListener("storage", refresh);
  window.addEventListener("pageshow", refresh);
  refresh();

  function count(path, query) {
    try {
      if (skip.checked || !allowed() || location.pathname !== path ||
          !navigator.onLine || localStorage.getItem(key) === "1") return;
      fetch(endpoint + query, {
        mode: "no-cors", credentials: "omit", referrerPolicy: "no-referrer",
        cache: "no-store",
      }).catch(() => {});
    } catch {
      // Storage restrictions and request blockers must never affect the app.
    }
  }

  if (location.pathname === root) {
    count(root, "?p=/fantasy-lifepath/");
    document.addEventListener("soc2-completed", () => count(root, "?p=character-completed&e=1"));
    document.addEventListener("soc2-exported", () => count(root, "?p=character-exported&e=1"));
  } else {
    count(root + "help/", "?p=help-viewed&e=1");
  }
})();
