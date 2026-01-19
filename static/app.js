const form = document.getElementById("flyerForm");
const resultsDiv = document.getElementById("results");

form.onsubmit = async (e) => {
  e.preventDefault();

  // Clear previous results
  resultsDiv.innerHTML = `
    <h3>Generating flyers…</h3>
    <p>Please wait, this may take a few seconds ⏳</p>
  `;

  const formData = new FormData(form);

  try {
    const res = await fetch("/generate-flyers", {
      method: "POST",
      body: formData
    });

    if (!res.ok) {
      const text = await res.text();
      throw new Error(text || "Server error");
    }

    const data = await res.json();

    let html = "<h3>Results</h3><div style='display:flex; flex-wrap:wrap; gap:16px; justify-content:center;'>";

    if (data.classic) {
      html += `<img src="${data.classic}" alt="Classic Flyer">`;
    }

    if (data.modern) {
      html += `<img src="${data.modern}" alt="Modern Flyer">`;
    }

    if (data.premium) {
      html += `<img src="${data.premium}" alt="Premium Flyer">`;
    }

    html += "</div>";

    if (data.zip) {
      html += `
        <br>
        <a href="${data.zip}" style="display:inline-block;margin-top:24px;">
          Download ZIP
        </a>
      `;
    }

    resultsDiv.innerHTML = html;

  } catch (err) {
    console.error("❌ Error:", err);
    resultsDiv.innerHTML = `
      <h3 style="color:red;">Something went wrong ❌</h3>
      <p>${err.message}</p>
    `;
  }
};
