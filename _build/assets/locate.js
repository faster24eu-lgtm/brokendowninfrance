// Google Ads conversions: count taps on call and WhatsApp buttons.
(function () {
  var CALL = "AW-18517785509/lKHgCKe72MMdEKX3-_1E";
  var WA = "AW-18517785509/XPIsCKq72MMdEKX3-_1E";
  function track(label) {
    if (typeof window.gtag === "function") {
      window.gtag("event", "conversion", { send_to: label, transport_type: "beacon" });
    }
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest('a[href^="tel:"], a[href*="wa.me/"], .btn.loc');
    if (!a || a.getAttribute("href") === "tel:112") return; // 112 is not a lead
    if (a.matches('a[href^="tel:"]')) track(CALL); else track(WA);
  }, true);

  // Quote form: turns the answers into a WhatsApp message. Nothing is stored.
  document.addEventListener("submit", function (e) {
    var f = e.target.closest("form.quote[data-wa]");
    if (!f) return;
    e.preventDefault();
    var lines = ["Hi, I need a price to bring a vehicle home from France."];
    f.querySelectorAll("input, select").forEach(function (i) { lines.push(i.name + ": " + i.value.trim()); });
    track(WA);
    window.location.href = "https://wa.me/" + f.getAttribute("data-wa") + "?text=" + encodeURIComponent(lines.join("\n"));
  });
})();

// "Send my location on WhatsApp": gets the phone's GPS position and opens
// WhatsApp with a Google Maps pin already in the message. Falls back to a
// plain WhatsApp message if location is blocked or unavailable.
document.addEventListener("click", function (e) {
  var b = e.target.closest(".btn.loc");
  if (!b) return;
  var num = b.getAttribute("data-wa");
  var open = function (text) {
    window.location.href = "https://wa.me/" + num + "?text=" + encodeURIComponent(text);
  };
  var base = "Hi, I've broken down in France and need help getting home.";
  if (!navigator.geolocation) return open(base + " My location: ...");
  b.textContent = "Finding your location…";
  navigator.geolocation.getCurrentPosition(
    function (p) {
      var lat = p.coords.latitude.toFixed(5), lng = p.coords.longitude.toFixed(5);
      open(base + " My location: https://maps.google.com/?q=" + lat + "," + lng + " Vehicle: ... People with me: ...");
    },
    function () { open(base + " My location: ..."); },
    { enableHighAccuracy: true, timeout: 10000, maximumAge: 60000 }
  );
});

// "On a motorway?" buttons open the steps over the page. They stay plain links if this can't run.
document.addEventListener("click", function (e) {
  var d = document.getElementById("mw");
  if (!d || typeof d.showModal !== "function") return;
  if (e.target.closest("[data-mw]")) { e.preventDefault(); d.showModal(); }
  else if (e.target === d || e.target.closest(".mw-x")) d.close();
});
