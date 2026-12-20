/*
 * Passwort-Generator / Password generator / Generador de contraseñas
 *
 * Läuft komplett im Browser. Es wird nichts gesendet oder gespeichert.
 * Runs entirely in the browser. Nothing is sent or stored.
 *
 * Zufall: crypto.getRandomValues (kryptografisch sicher), ohne Modulo-Verzerrung.
 */
(function () {
  "use strict";

  var TEXT = {
    de: {
      length: "Länge",
      symbols: "Sonderzeichen verwenden (!?#…)",
      generate: "Neues Passwort",
      copy: "Kopieren",
      copied: "Kopiert ✓",
      copyFail: "Bitte von Hand markieren und kopieren",
      strength: "Stärke",
      levels: ["schwach", "okay", "stark", "sehr stark"],
      label: "Erzeugtes Passwort",
    },
    en: {
      length: "Length",
      symbols: "Use symbols (!?#…)",
      generate: "New password",
      copy: "Copy",
      copied: "Copied ✓",
      copyFail: "Please select and copy it by hand",
      strength: "Strength",
      levels: ["weak", "okay", "strong", "very strong"],
      label: "Generated password",
    },
    es: {
      length: "Longitud",
      symbols: "Usar símbolos (!?#…)",
      generate: "Nueva contraseña",
      copy: "Copiar",
      copied: "Copiada ✓",
      copyFail: "Selecciónala y cópiala a mano",
      strength: "Seguridad",
      levels: ["débil", "aceptable", "fuerte", "muy fuerte"],
      label: "Contraseña generada",
    },
  };

  // Ohne leicht verwechselbare Zeichen (l, I, 1, O, 0), damit man es auch abtippen kann.
  var LOWER = "abcdefghijkmnopqrstuvwxyz";
  var UPPER = "ABCDEFGHJKLMNPQRSTUVWXYZ";
  var DIGITS = "23456789";
  var SYMBOLS = "!?#$%&*+-=_@";

  // Gleichverteilte Zufallszahl in [0, max) – Ablehnungsverfahren gegen Modulo-Verzerrung.
  function randomInt(max) {
    var limit = Math.floor(0x100000000 / max) * max;
    var buf = new Uint32Array(1);
    do {
      crypto.getRandomValues(buf);
    } while (buf[0] >= limit);
    return buf[0] % max;
  }

  function generate(length, useSymbols) {
    var groups = [LOWER, UPPER, DIGITS];
    if (useSymbols) groups.push(SYMBOLS);
    var alphabet = groups.join("");
    var pw;
    // So lange neu würfeln, bis jede Zeichengruppe vorkommt (manche Seiten verlangen das).
    do {
      pw = "";
      for (var i = 0; i < length; i++) pw += alphabet[randomInt(alphabet.length)];
    } while (
      !groups.every(function (g) {
        return pw.split("").some(function (c) {
          return g.indexOf(c) !== -1;
        });
      })
    );
    return { password: pw, bits: Math.round(length * Math.log2(alphabet.length)) };
  }

  function level(bits) {
    if (bits < 60) return 0;
    if (bits < 80) return 1;
    if (bits < 110) return 2;
    return 3;
  }

  function el(tag, attrs, text) {
    var e = document.createElement(tag);
    for (var k in attrs || {}) e.setAttribute(k, attrs[k]);
    if (text) e.textContent = text;
    return e;
  }

  function init(root) {
    var lang = (document.documentElement.lang || "de").slice(0, 2);
    var t = TEXT[lang] || TEXT.en;

    root.innerHTML = "";
    var output = el("input", {
      type: "text", readonly: "", class: "pwgen-output",
      "aria-label": t.label, spellcheck: "false", autocomplete: "off",
    });

    var lenRange = el("input", { type: "range", min: "12", max: "40", value: "20", id: "pwgen-len" });
    var lenValue = el("strong", {}, "20");
    var lenLabel = el("label", { for: "pwgen-len" }, t.length + ": ");
    lenLabel.appendChild(lenValue);

    var symBox = el("input", { type: "checkbox", id: "pwgen-sym", checked: "" });
    var symLabel = el("label", { for: "pwgen-sym" }, " " + t.symbols);

    var genBtn = el("button", { type: "button", class: "md-button md-button--primary" }, t.generate);
    var copyBtn = el("button", { type: "button", class: "md-button" }, t.copy);

    var meter = el("div", { class: "pwgen-meter" });
    var meterBar = el("span");
    meter.appendChild(meterBar);
    var meterText = el("div", { class: "pwgen-strength" });

    function refresh() {
      lenValue.textContent = lenRange.value;
      var r = generate(parseInt(lenRange.value, 10), symBox.checked);
      output.value = r.password;
      var lv = level(r.bits);
      meterBar.style.width = (25 * (lv + 1)) + "%";
      meterBar.className = "pwgen-lv" + lv;
      meterText.textContent = t.strength + ": " + t.levels[lv] + " (~" + r.bits + " Bit)";
      copyBtn.textContent = t.copy;
    }

    copyBtn.addEventListener("click", function () {
      var done = function () { copyBtn.textContent = t.copied; };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(output.value).then(done, function () {
          output.select(); copyBtn.textContent = t.copyFail;
        });
      } else {
        output.select();
        try { document.execCommand("copy") ? done() : (copyBtn.textContent = t.copyFail); }
        catch (e) { copyBtn.textContent = t.copyFail; }
      }
    });
    genBtn.addEventListener("click", refresh);
    lenRange.addEventListener("input", refresh);
    symBox.addEventListener("change", refresh);

    var rowOpts = el("div", { class: "pwgen-row" });
    rowOpts.appendChild(lenLabel);
    rowOpts.appendChild(lenRange);
    var rowSym = el("div", { class: "pwgen-row" });
    rowSym.appendChild(symBox);
    rowSym.appendChild(symLabel);
    var rowBtns = el("div", { class: "pwgen-row" });
    rowBtns.appendChild(genBtn);
    rowBtns.appendChild(copyBtn);

    [output, meter, meterText, rowOpts, rowSym, rowBtns].forEach(function (n) { root.appendChild(n); });
    refresh();
  }

  function start() {
    var root = document.getElementById("pwgen");
    if (root && window.crypto && crypto.getRandomValues) init(root);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
