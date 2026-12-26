// Runs Python away from the page, so an endless loop cannot freeze it.
importScripts("https://cdn.jsdelivr.net/pyodide/v0.28.3/full/pyodide.js");
const ready = loadPyodide();

onmessage = async (event) => {
  let output = "";
  try {
    const py = await ready;
    postMessage({ started: true });
    py.setStdout({ batched: (s) => (output += s + "\n") });
    await py.runPythonAsync(event.data, { globals: py.toPy({}) });
    postMessage({ output });
  } catch (e) {
    postMessage({ output: output + e.message, error: true });
  }
};
