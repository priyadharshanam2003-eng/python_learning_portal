const button = document.getElementById("run");
const out = document.getElementById("output");
const result = document.getElementById("result");
let worker = new Worker("/static/worker.js");
let timer;

function finish(text) {
  clearTimeout(timer);
  button.disabled = false;
  out.textContent = text;
}

button.addEventListener("click", () => {
  button.disabled = true;
  result.textContent = "";
  out.textContent = "Loading Python...";

  worker.onmessage = ({ data }) => {
    if (data.started) {
      timer = setTimeout(() => {
        worker.terminate();
        worker = new Worker("/static/worker.js");
        finish("Stopped: the code ran for more than 5 seconds.");
      }, 5000);
      return;
    }
    finish(data.output);
    const passed = !data.error && data.output.trim() === button.dataset.expected.trim();
    result.textContent = passed ? "Passed!" : "Not yet. Check the task and try again.";
    if (passed) saveProgress(button.dataset.slug);
  };
  worker.onerror = () => finish("Python could not load. Check your internet and reload.");
  worker.postMessage(document.getElementById("code").value);
});

function saveProgress(slug) {
  fetch(`/progress/${slug}`, { method: "POST" });
}
