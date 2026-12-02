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
