const form = document.getElementById("prediction-form");
const empty = document.getElementById("result-empty");
const content = document.getElementById("result-content");
const loading = document.getElementById("loading");
const errorBox = document.getElementById("error");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  errorBox.hidden = true;
  empty.hidden = true;
  content.hidden = true;
  loading.hidden = false;

  const data = Object.fromEntries(new FormData(form).entries());
  for (const key of ["Administrative", "Informational", "ProductRelated", "OperatingSystems", "Browser", "Region", "TrafficType"]) {
    data[key] = Number(data[key]);
  }
  for (const key of ["Administrative_Duration", "Informational_Duration", "ProductRelated_Duration", "BounceRates", "ExitRates", "PageValues", "SpecialDay"]) {
    data[key] = Number(data[key]);
  }

  try {
    const response = await fetch("/predict", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(data)
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Unable to make prediction.");

    document.getElementById("result-label").textContent = result.label;
    document.getElementById("result-message").textContent = result.message;
    document.getElementById("probability-text").textContent = `${result.probability}%`;
    document.getElementById("meter-fill").style.width = `${result.probability}%`;
    document.getElementById("result-symbol").textContent = result.prediction ? "↗" : "↘";
    document.getElementById("result-symbol").style.background = result.prediction ? "#eaf4ed" : "#f1f2ef";
    document.getElementById("result-symbol").style.color = result.prediction ? "#1e7655" : "#69756d";
    content.hidden = false;
  } catch (err) {
    errorBox.textContent = err.message;
    errorBox.hidden = false;
  } finally {
    loading.hidden = true;
  }
});

document.getElementById("reset-btn").addEventListener("click", () => {
  form.reset();
  document.getElementById("meter-fill").style.width = "0%";
  content.hidden = true;
  errorBox.hidden = true;
  empty.hidden = false;
});
