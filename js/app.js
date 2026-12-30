document.addEventListener("DOMContentLoaded", () => {
  console.log("ATLAS AI initialized");

  const status = document.getElementById("atlas-status");

  if (status) {
    status.textContent = "ATLAS AI System Ready";
  }
});