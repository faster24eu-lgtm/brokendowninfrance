// Small helpers on three guides. Everything runs on the visitor's phone; nothing is sent or stored.
(function () {
  // 1. Repair or bring home
  var c = document.querySelector("form.calc");
  if (c) {
    var out = c.querySelector("output");
    var n = function (k) { return Math.max(0, parseFloat(c.elements[k].value) || 0); };
    var money = function (x) { return "€" + Math.round(x).toLocaleString("en-GB"); };
    var sum = function () {
      var ready = c.elements.repair.value && c.elements.transport.value && c.elements.ukrepair.value;
      if (!ready) { out.textContent = "Fill in the three boxes marked * to see the result."; return; }
      var fr = n("repair") + n("days") * (n("hotel") + n("hire") + n("storage")) + n("travel");
      var uk = n("transport") + n("ukrepair"), worth = n("worth"), gap = Math.abs(fr - uk), t;
      if (gap <= 0.1 * Math.max(fr, uk)) t = "There's little in it, so choose whichever gets you home with less trouble.";
      else t = (fr < uk ? "Repairing it in France" : "Bringing it home") + " works out about " + money(gap) + " cheaper.";
      if (worth && Math.min(fr, uk) > worth) t += " But both cost more than the car is worth, so think about selling or scrapping it.";
      out.textContent = "";
      [["Repair in France", money(fr)], ["Bring it home", money(uk)]].forEach(function (r) {
        var p = document.createElement("span"), b = document.createElement("strong");
        p.textContent = r[0] + " "; b.textContent = r[1]; p.appendChild(b); out.appendChild(p);
      });
      var e = document.createElement("em"); e.textContent = t; out.appendChild(e);
    };
    c.addEventListener("input", sum);
    c.addEventListener("submit", function (e) { e.preventDefault(); sum(); });
    sum();
  }

  // 2. Message to a French garage
  var g = document.querySelector("form.garage");
  if (g) {
    var fr = g.querySelector(".g-fr"), en = g.querySelector(".g-en"), say = g.querySelector(".g-say");
    var write = function () {
      var plate = g.elements.plate.value.trim().toUpperCase(), name = g.elements.name.value.trim();
      var F = ["Bonjour,", "Je vous écris au sujet de mon véhicule" + (plate ? " immatriculé " + plate : "") + ", qui est dans votre garage."];
      var E = ["Hello,", "I'm writing about my vehicle" + (plate ? ", registration " + plate : "") + ", which is at your garage."];
      g.querySelectorAll("input[type=checkbox]:checked").forEach(function (i) {
        F.push(i.getAttribute("data-fr")); E.push(i.getAttribute("data-en"));
      });
      F.push("Merci d'avance. Cordialement," + (name ? "\n" + name : ""));
      E.push("Thank you in advance. Kind regards," + (name ? "\n" + name : ""));
      fr.textContent = F.join("\n"); en.textContent = E.join("\n");
      g.querySelector(".g-mail").href = "mailto:?subject=" + encodeURIComponent("Mon véhicule" + (plate ? " " + plate : "")) +
        "&body=" + encodeURIComponent(F.join("\n"));
      say.textContent = "";
    };
    g.addEventListener("input", write);
    g.addEventListener("submit", function (e) { e.preventDefault(); });
    g.querySelector(".g-copy").addEventListener("click", function () {
      var fail = function () {
        var r = document.createRange(); r.selectNodeContents(fr);
        var s = getSelection(); s.removeAllRanges(); s.addRange(r);
        say.textContent = "The French is selected. Press and hold it to copy.";
      };
      if (!navigator.clipboard) return fail();
      navigator.clipboard.writeText(fr.textContent).then(function () { say.textContent = "Copied. Now paste it into your message."; }, fail);
    });
    write();
  }

  // 3. Hear the French phrases
  var cells = document.querySelectorAll("td[lang=fr]"), S = window.speechSynthesis;
  if (cells.length && S && window.SpeechSynthesisUtterance) {
    var voice = function () { return S.getVoices().filter(function (v) { return /^fr/i.test(v.lang); })[0]; };
    var add = function () {
      if (!voice() || document.querySelector(".hear")) return; // no French voice on this phone
      cells.forEach(function (td) {
        var b = document.createElement("button"), text = td.textContent;
        b.type = "button"; b.className = "hear"; b.lang = "en"; b.textContent = "▶ Play";
        b.setAttribute("aria-label", "Play in French: " + text);
        b.addEventListener("click", function () {
          var u = new SpeechSynthesisUtterance(text.replace(" / ", " ou "));
          u.lang = "fr-FR"; u.voice = voice(); u.rate = 0.85; S.cancel(); S.speak(u);
        });
        td.appendChild(b);
      });
      var t = document.getElementById("hear-tip"); if (t) t.hidden = false;
    };
    add();
    if (S.addEventListener) S.addEventListener("voiceschanged", add);
  }
})();
