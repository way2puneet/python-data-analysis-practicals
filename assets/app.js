/* Practical Companion: copy, run and the in-browser Python runner (Pyodide). */
(function () {
  'use strict';
  var PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v314.0.8/full/';
  var EXTRA = { seaborn: 'seaborn', plotly: 'plotly', openpyxl: 'openpyxl' };
  var pyPromise = null, installed = {}, busy = false;

  /* ---------- copy ---------- */
  function copyText(text, btn) {
    function done(ok) {
      var old = btn.textContent;
      btn.textContent = ok ? 'Copied!' : 'Press Ctrl+C';
      setTimeout(function () { btn.textContent = old; }, 1600);
    }
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(function () { done(true); }, function () { fallback(); });
    } else fallback();
    function fallback() {
      var t = document.createElement('textarea');
      t.value = text; t.style.position = 'fixed'; t.style.opacity = '0';
      document.body.appendChild(t); t.select();
      var ok = false; try { ok = document.execCommand('copy'); } catch (e) {}
      document.body.removeChild(t); done(ok);
    }
  }

  /* ---------- python ---------- */
  var PRELUDE = [
    'import sys, io, os, base64, linecache, traceback, contextlib',
    'import js',
    'os.makedirs("/home/pyodide/work", exist_ok=True)',
    'os.chdir("/home/pyodide/work")',
    'def _emit(kind, data):',
    '    js.pyEmit(kind, data)',
    'def _show_figs(*a, **k):',
    '    import matplotlib.pyplot as plt',
    '    for n in plt.get_fignums():',
    '        buf = io.BytesIO()',
    '        plt.figure(n).savefig(buf, format="png", dpi=96, bbox_inches="tight")',
    '        sys.stdout.flush()',
    '        _emit("img", base64.b64encode(buf.getvalue()).decode())',
    '    plt.close("all")',
    'import warnings',
    'warnings.filterwarnings("ignore", message=r"The [xy] parameter as float")',
    'def _patch():',
    '    if "matplotlib" in sys.modules or True:',
    '        try:',
    '            import matplotlib',
    '            matplotlib.use("Agg")',
    '            import matplotlib.pyplot as plt',
    '            plt.show = _show_figs',
    '            plt.close("all")',
    '            plt.style.use("default")',
    '        except ImportError:',
    '            pass',
    '    try:',
    '        import plotly.basedatatypes as bdt',
    '        def _pshow(self, *a, **k):',
    '            sys.stdout.flush()',
    '            _emit("html", self.to_html(include_plotlyjs="cdn", full_html=True))',
    '        bdt.BaseFigure.show = _pshow',
    '    except ImportError:',
    '        pass',
    'def _run(deps, code):',
    '    _patch()',
    '    g = {"__name__": "__main__"}',
    '    for i, d in enumerate(deps):',
    '        with contextlib.redirect_stdout(io.StringIO()):',
    '            exec(compile(d, "<earlier program>", "exec"), g)',
    '        try:',
    '            import matplotlib.pyplot as plt; plt.close("all")',
    '        except ImportError:',
    '            pass',
    '    fname = "program.py"',
    '    linecache.cache[fname] = (len(code), None, code.splitlines(True), fname)',
    '    try:',
    '        exec(compile(code, fname, "exec"), g)',
    '        if "matplotlib.pyplot" in sys.modules:',
    '            import matplotlib.pyplot as plt',
    '            if plt.get_fignums():',
    '                _show_figs()',
    '    except SystemExit:',
    '        pass',
    '    except BaseException as e:',
    '        sys.stdout.flush()',
    '        frames = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == fname]',
    '        lines = []',
    '        if frames:',
    '            lines.append("Traceback (most recent call last):")',
    '            for f in frames:',
    '                lines.append(f\'  File "program.py", line {f.lineno}\')',
    '                if f.line:',
    '                    lines.append("    " + f.line.strip())',
    '        lines.extend(l.rstrip("\\n") for l in traceback.format_exception_only(type(e), e))',
    '        print("\\n".join(lines), file=sys.stderr)',
    '    finally:',
    '        sys.stdout.flush(); sys.stderr.flush()'
  ].join('\n');

  function loadScript(src) {
    return new Promise(function (res, rej) {
      var s = document.createElement('script');
      s.src = src; s.onload = res; s.onerror = function () { rej(new Error('Could not load ' + src)); };
      document.head.appendChild(s);
    });
  }

  var sink = null; // current output element
  window.pyEmit = function (kind, data) {
    if (!sink) return;
    if (kind === 'img') {
      var im = document.createElement('img');
      im.src = 'data:image/png;base64,' + data; im.alt = 'Chart drawn by the program';
      sink.appendChild(im);
    } else if (kind === 'html') {
      var f = document.createElement('iframe');
      f.setAttribute('sandbox', 'allow-scripts');
      f.setAttribute('title', 'Interactive chart');
      f.srcdoc = data;
      sink.appendChild(f);
    }
  };
  function write(text, cls) {
    if (!sink) return;
    var last = sink.lastChild;
    if (last && last.nodeName === 'SPAN' && last.className === (cls || '')) {
      last.textContent += text;
    } else {
      var sp = document.createElement('span');
      sp.className = cls || ''; sp.textContent = text;
      sink.appendChild(sp);
    }
  }

  function getPy(status) {
    if (!pyPromise) {
      pyPromise = (async function () {
        status('Loading Python in the browser (first time only)…');
        await loadScript(PYODIDE + 'pyodide.js');
        var py = await window.loadPyodide({ indexURL: PYODIDE });
        py.setStdout({ batched: function (s) { write(s + '\n'); } });
        py.setStderr({ batched: function (s) { write(s + '\n', 'e'); } });
        await py.loadPackage('micropip');
        py.runPython(PRELUDE);
        return py;
      })();
      pyPromise.catch(function () { pyPromise = null; });
    }
    return pyPromise;
  }

  async function runCode(code, deps, out, status) {
    var py = await getPy(status);
    var all = deps.join('\n') + '\n' + code;
    status('Loading libraries…');
    await py.loadPackagesFromImports(all);
    var need = [];
    Object.keys(EXTRA).forEach(function (m) {
      if (new RegExp('\\b' + m + '\\b').test(all) && !installed[m]) need.push(EXTRA[m]);
    });
    if (/excel/i.test(all) && !installed.openpyxl && need.indexOf('openpyxl') < 0) need.push('openpyxl');
    if (need.length) {
      status('Installing ' + need.join(', ') + '…');
      var micropip = py.pyimport('micropip');
      await micropip.install(need);
      need.forEach(function (n) { installed[n] = true; });
    }
    status('Running…');
    out.hidden = false; out.textContent = ''; sink = out;
    py.globals.set('_deps', py.toPy(deps));
    py.globals.set('_code', code);
    var t0 = performance.now();
    await py.runPythonAsync('_run(_deps, _code)');
    if (!out.childNodes.length) write('(The program ran without printing anything.)\n', 'e');
    status('Finished in ' + ((performance.now() - t0) / 1000).toFixed(1) + ' s');
  }

  function setupRunner(r) {
    var ed = r.querySelector('.editor'), out = r.querySelector('.out'), st = r.querySelector('.status');
    var original = ed.value, deps = JSON.parse(r.getAttribute('data-deps') || '[]');
    var runBtn = r.querySelector('[data-act=exec]');
    function status(t) { st.textContent = t; }
    ed.addEventListener('keydown', function (e) {
      if (e.key === 'Tab' && !e.shiftKey) {
        e.preventDefault();
        var s = ed.selectionStart, en = ed.selectionEnd;
        ed.value = ed.value.slice(0, s) + '    ' + ed.value.slice(en);
        ed.selectionStart = ed.selectionEnd = s + 4;
      } else if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        e.preventDefault(); go();
      }
    });
    function fit() { ed.style.height = 'auto'; ed.style.height = Math.min(ed.scrollHeight + 6, window.innerHeight * 0.7) + 'px'; }
    fit();
    async function go() {
      if (busy) return;
      busy = true; runBtn.disabled = true;
      try { await runCode(ed.value, deps, out, status); }
      catch (err) {
        out.hidden = false;
        var msg = String(err && err.message || err);
        write('\n' + msg.split('\n').slice(-6).join('\n') + '\n', 'e');
        status(/load|fetch|network/i.test(msg) ? 'Could not reach the Python download server. Check the internet connection and try again.' : 'Stopped with an error.');
      } finally { busy = false; runBtn.disabled = false; sink = null; }
    }
    runBtn.addEventListener('click', go);
    r.querySelector('[data-act=reset]').addEventListener('click', function () { ed.value = original; fit(); status('Code reset.'); });
    r._go = go;
  }

  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-act]');
    if (!b) return;
    var act = b.getAttribute('data-act');
    if (act === 'copy') {
      var box = b.closest('.code');
      copyText(box.querySelector('.src').value, b);
    } else if (act === 'run') {
      var r = document.getElementById('run');
      if (r) {
        r.scrollIntoView({ behavior: 'smooth', block: 'start' });
        if (r._go) r._go();
      }
    }
  });

  document.querySelectorAll('.runner').forEach(setupRunner);
})();
