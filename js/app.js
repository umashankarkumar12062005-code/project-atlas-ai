document.addEventListener("DOMContentLoaded", () => {
  console.log("ATLAS AI initialized");

  const status = document.getElementById("atlas-status");

  if (status) {
    status.textContent = "ATLAS AI System Ready";
  }
});

window.dismissNewYear = () => {
  document.getElementById("nyOverlay").classList.add("hidden");
  cancelAnimationFrame(animId);
  const audio = document.getElementById("introAudio");
  if (audio) {
    audio.currentTime = 0;
    audio.play().catch(err => console.log("Audio play error:", err));
  }
};
