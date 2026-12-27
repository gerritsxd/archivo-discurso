// "¿Algún error?" on appearance pages: a reader flags a turn (wrong person, wrong words,
// wrong minute, other) or the whole appearance. Sent to api/report for human review.
// No cookies; localStorage only remembers which turns this browser already reported.
// All text is inserted with textContent, never innerHTML.
(function () {
  "use strict";
  var art = document.querySelector("article.item[data-id]");
  if (!art) return;
  var itemId = art.getAttribute("data-id");
  var KINDS = [["persona", "No lo dijo esta persona"], ["texto", "El texto está mal transcrito"],
               ["minuto", "El minuto no coincide"], ["otro", "Otra cosa"]];
  var KEY = "discurso-reportados";
  var done = {};
  try { done = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { done = {}; }
  var formN = 0;

  function el(tag, attrs, text) {
    var e = document.createElement(tag);
    for (var k in attrs || {}) e.setAttribute(k, attrs[k]);
    if (text) e.textContent = text;
    return e;
  }

  function remember(key) {
    done[key] = 1;
    try { localStorage.setItem(KEY, JSON.stringify(done)); } catch (e) { /* private mode: fine */ }
  }

  function openForm(btn, host, t) {
    var key = itemId + "@" + (t === null ? "all" : t);
    var open = host.querySelector(".repf");
    if (open) { open.remove(); btn.setAttribute("aria-expanded", "false"); return; }
    var n = ++formN;
    var f = el("form", { "class": "repf", novalidate: "" });
    var fs = el("fieldset");
    fs.appendChild(el("legend", null, t === null ? "¿Qué está mal en esta aparición?" : "¿Qué está mal en esta intervención?"));
    KINDS.forEach(function (k, i) {
      var id = "rk" + n + "-" + k[0];
      var lab = el("label", { "for": id });
      var r = el("input", { type: "radio", name: "kind", id: id, value: k[0] });
      if (i === 0) r.required = true;
      lab.appendChild(r);
      lab.appendChild(document.createTextNode(" " + k[1]));
      fs.appendChild(lab);
    });
    f.appendChild(fs);
    var nid = "rn" + n;
    f.appendChild(el("label", { "for": nid, "class": "repl" }, "Detalles: qué debería poner, o quién lo dice (opcional; obligatorio en «Otra cosa»)"));
    var ta = el("textarea", { id: nid, maxlength: "1000", rows: "3" });
    f.appendChild(ta);
    f.appendChild(el("p", { "class": "note" }, "Lo revisa una persona antes de cambiar nada. No escribas datos personales."));
    var row = el("div", { "class": "repb" });
    var send = el("button", { type: "submit" }, "Enviar aviso");
    var cancel = el("button", { type: "button", "class": "ghost" }, "Cancelar");
    row.appendChild(send);
    row.appendChild(cancel);
    f.appendChild(row);
    var status = el("p", { "class": "note", role: "status" });
    f.appendChild(status);
    cancel.addEventListener("click", function () { f.remove(); btn.setAttribute("aria-expanded", "false"); btn.focus(); });
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var picked = f.querySelector("input[name=kind]:checked");
      var note = ta.value.trim();
      if (!picked) { status.textContent = "Elige qué está mal."; return; }
      if (picked.value === "otro" && !note) { status.textContent = "Cuéntanos qué está mal en «Detalles»."; ta.focus(); return; }
      send.disabled = true;
      status.textContent = "Enviando…";
      fetch("../api/report", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ item_id: itemId, t: t, kind: picked.value, note: note })
      }).then(function (r) {
        return r.json().catch(function () { return {}; }).then(function (d) { return { ok: r.ok, code: r.status, d: d }; });
      }).then(function (res) {
        if (res.ok) {
          remember(key);
          f.remove();
          btn.textContent = "Aviso enviado. Gracias.";
          btn.disabled = true;
          btn.removeAttribute("aria-expanded");
          return;
        }
        send.disabled = false;
        status.textContent = res.code === 429
          ? (res.d.error || "Demasiados avisos seguidos. Espera un minuto y vuelve a intentarlo.")
          : "No se ha podido enviar. Inténtalo más tarde.";
      }).catch(function () {
        send.disabled = false;
        status.textContent = "No se ha podido enviar. Inténtalo más tarde.";
      });
    });
    host.appendChild(f);
    btn.setAttribute("aria-expanded", "true");
    f.querySelector("input").focus();
  }

  function addButton(container, host, t, label) {
    var key = itemId + "@" + (t === null ? "all" : t);
    var b = el("button", { type: "button", "class": "rep", "aria-expanded": "false" }, label);
    if (done[key]) { b.textContent = "Aviso enviado. Gracias."; b.disabled = true; }
    b.addEventListener("click", function () { openForm(b, host, t); });
    container.appendChild(b);
  }

  Array.prototype.forEach.call(document.querySelectorAll(".turn[data-t]"), function (turn) {
    addButton(turn.querySelector(".th"), turn, parseInt(turn.getAttribute("data-t"), 10), "¿Algún error?");
  });
  var whole = document.getElementById("rep-item");
  if (whole) addButton(whole, whole, null, "Comunicar un error en esta aparición");
})();
