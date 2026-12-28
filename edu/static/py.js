/* Runs Python in a separate thread, so an endless loop can be stopped without freezing the page. */
const V = 'https://cdn.jsdelivr.net/pyodide/v0.29.3/full/';
let ready;
const start = () => ready ??= (async () => { importScripts(V + 'pyodide.js'); const py = await loadPyodide({ indexURL: V }); await py.runPythonAsync(HARNESS); return py; })();
onmessage = async ({ data: { id, code, check, lang } }) => {
  try {
    const py = await start(); if (code.includes('hashlib')) await py.loadPackage('hashlib', { messageCallback() {} }); await py.loadPackagesFromImports(code + '\n' + (check || ''), { messageCallback() {} }); postMessage({ id, state: 'running' });
    const f = py.globals.get('lab_run'), r = await f(code, check || '', lang || 'en'); const o = r.toJs({ dict_converter: Object.fromEntries }); r.destroy(); postMessage({ id, state: 'done', ...o });
  } catch (e) { postMessage({ id, state: 'broken', msg: String(e.message || e).split('\n').pop() }); }
};
