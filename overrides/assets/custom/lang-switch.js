/*
 * Sprachumschalter: auf derselben Seite bleiben.
 *
 * Jede Sprache ist ein eigener Build (/, /en/, /es/) mit denselben Dateinamen.
 * Dieses Skript ändert die Links im Sprachumschalter so, dass z. B. von
 * /sicher-im-netz/passwords/ auf /sicher-im-netz/en/passwords/ gewechselt wird
 * statt auf die englische Startseite.
 */
(function () {
  "use strict";

  function start() {
    var links = document.querySelectorAll("a.md-select__link[hreflang]");
    if (!links.length) return;

    var current = (document.documentElement.lang || "").slice(0, 2);
    var roots = {};
    links.forEach(function (a) {
      roots[a.getAttribute("hreflang")] = new URL(a.href, location.href).pathname;
    });

    var myRoot = roots[current];
    if (!myRoot || location.pathname.indexOf(myRoot) !== 0) return;

    // Unterseite relativ zur eigenen Sprach-Wurzel, z. B. "passwords/#anker"
    var rest = location.pathname.slice(myRoot.length);
    // Die deutsche Wurzel "/" enthält auch "/en/..." – das schließen wir aus
    var first = rest.split("/")[0];
    if (roots[first] && first !== current) return;

    links.forEach(function (a) {
      a.href = roots[a.getAttribute("hreflang")] + rest;
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
