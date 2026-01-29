// API client (loaded before ui.js/app.js and attached to window)
// Uses current origin by default so it works regardless of port (5051, etc).
(function () {
  const baseUrl = `${window.location.protocol}//${window.location.hostname}${window.location.port ? `:${window.location.port}` : ""}`;

  async function getSimilarNames(name) {
    const res = await fetch(`${baseUrl}/similar_names`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name })
    });

    const data = await res.json().catch(() => ({}));

    if (!res.ok) {
      throw new Error(data.error || `Request failed (${res.status})`);
    }

    return data.similar_names || [];
  }

  window.API = { baseUrl, getSimilarNames };
})();
