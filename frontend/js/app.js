const statusText = document.getElementById("status");

fetch("/api/health")
  .then((response) => {
    if (!response.ok) throw new Error(response.status);
    statusText.textContent = "Server connected.";
  })
  .catch(() => {
    statusText.textContent = "Server not reachable.";
  });
