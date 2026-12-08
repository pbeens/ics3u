/*
  Predict-and-step visualizer.

  Each .stepper element holds its Python source in a hidden <pre>. The widget
  shows the code, a prediction box, and Step / Run all / Start over buttons.
  Step and Run all stay locked until the student locks in a prediction. The
  prediction can be changed until the program starts; Start over opens it
  again for a new try, and earlier tries are kept for the copied record. When
  the run finishes, the prediction is compared with the real output line by
  line, and a Copy button puts both (with module, lesson, slide, and title)
  on the clipboard for the student to paste wherever the teacher collects.
  On the first Step, Python (Pyodide) runs the whole program once with a line
  tracer, recording the output and variables after every line. The buttons
  then move through those recorded steps.
*/
(function () {
  "use strict";

  const PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v0.28.1/full/";
  const MAX_STEPS = 2000;
  let pyodidePromise = null;

  const TRACER = `
import sys, io, types, json

def __stepper_trace(src, max_steps, inputs=None):
    events = []
    out = io.StringIO()
    g = {"__name__": "__main__"}
    answers = list(inputs or [])

    def typed_input(prompt=""):
        out.write(str(prompt))
        if not answers:
            raise EOFError("this box has no more typed answers")
        answer = answers.pop(0)
        out.write(answer + "\\n")
        return answer

    g["input"] = typed_input

    def snapshot(line):
        variables = {}
        for k, v in g.items():
            if k.startswith("__") or isinstance(v, types.ModuleType) or callable(v):
                continue
            variables[k] = repr(v)
        events.append({"line": line, "out": out.getvalue(), "vars": variables})

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != "<student>":
            return None
        if event == "line":
            if len(events) >= max_steps:
                raise RuntimeError("Stopped after too many steps")
            snapshot(frame.f_lineno)
        return tracer

    error = None
    old_stdout = sys.stdout
    sys.stdout = out
    try:
        code = compile(src, "<student>", "exec")
        sys.settrace(tracer)
        exec(code, g)
    except SyntaxError as e:
        error = {"type": type(e).__name__, "message": str(e.msg), "line": e.lineno}
    except Exception as e:
        tb = e.__traceback__
        line = None
        while tb is not None:
            if tb.tb_frame.f_code.co_filename == "<student>":
                line = tb.tb_lineno
            tb = tb.tb_next
        error = {"type": type(e).__name__, "message": str(e), "line": line}
    finally:
        sys.settrace(None)
        sys.stdout = old_stdout
    snapshot(None)
    return json.dumps({"events": events, "error": error})
`;

  function loadPython() {
    if (!pyodidePromise) {
      pyodidePromise = new Promise((resolve, reject) => {
        const start = () =>
          window.loadPyodide({ indexURL: PYODIDE_URL })
            .then(async (py) => { await py.runPythonAsync(TRACER); resolve(py); })
            .catch(reject);
        if (window.loadPyodide) { start(); return; }
        const s = document.createElement("script");
        s.src = PYODIDE_URL + "pyodide.js";
        s.onload = start;
        s.onerror = () => reject(new Error("Could not load Python"));
        document.head.appendChild(s);
      });
    }
    return pyodidePromise;
  }

  function el(tag, cls, text) {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined) e.textContent = text;
    return e;
  }

  function build(root) {
    const sourceEl = root.querySelector(".stepper-source");
    const source = sourceEl.textContent;
    const inputs = root.dataset.input ? root.dataset.input.split("|") : [];
    sourceEl.remove();
    const lines = source.split("\n");

    // Code panel
    const codePanel = el("div", "stepper-code");
    const lineEls = lines.map((text, i) => {
      const row = el("div", "stepper-line");
      row.appendChild(el("span", "stepper-arrow", ""));
      row.appendChild(el("span", "stepper-num", String(i + 1)));
      row.appendChild(el("span", "stepper-text", text || " "));
      codePanel.appendChild(row);
      return row;
    });
    const legend = el("div", "stepper-legend");
    legend.innerHTML = '<span class="stepper-key stepper-key-ran"></span> line that just ran' +
      ' &nbsp; <span class="stepper-key stepper-key-next">&#10140;</span> next line to run';

    // Controls
    const controls = el("div", "stepper-controls");
    const btnStep = el("button", "stepper-btn stepper-btn-primary", "Step ▶");
    const btnBack = el("button", "stepper-btn", "◀ Back");
    const btnAll = el("button", "stepper-btn", "Run all ▶▶");
    const btnReset = el("button", "stepper-btn", "Start over");
    [btnStep, btnBack, btnAll, btnReset].forEach((b) => { b.type = "button"; controls.appendChild(b); });
    const START_MSG = "Read the code, write your prediction, then lock it in.";
    const status = el("div", "stepper-status", START_MSG);

    // Side panel
    const side = el("div", "stepper-side");
    const predHead = el("div", "stepper-pred-head");
    predHead.appendChild(el("div", "stepper-label", "Your prediction"));
    side.appendChild(predHead);
    const prediction = el("textarea", "stepper-prediction");
    prediction.rows = Math.min(Math.max(lines.length - 2, 3), 8);
    prediction.placeholder = "What will this program print?";
    prediction.spellcheck = false;
    side.appendChild(prediction);
    const btnLock = el("button", "stepper-btn stepper-btn-lock", "Lock in prediction");
    btnLock.type = "button";
    btnLock.disabled = true;
    predHead.appendChild(btnLock);
    side.appendChild(el("div", "stepper-label", "Output"));
    const output = el("pre", "stepper-output", "");
    side.appendChild(output);
    const varsLabel = el("div", "stepper-label", "Variables");
    const varsBox = el("div", "stepper-vars");
    side.appendChild(varsLabel);
    side.appendChild(varsBox);
    varsLabel.hidden = true;
    varsBox.hidden = true;

    const left = el("div", "stepper-left");
    left.appendChild(codePanel);
    left.appendChild(legend);
    if (inputs.length) {
      left.appendChild(el("div", "stepper-inputs",
        "When the program asks for input, this box types: " + inputs.join(", ")));
    }

    const body = el("div", "stepper-body");
    body.appendChild(left);
    body.appendChild(side);
    root.appendChild(body);
    root.appendChild(controls);
    root.appendChild(status);

    // Comparison, shown when the run finishes
    const compare = el("div", "stepper-compare");
    compare.hidden = true;
    // Pages scroll, so the comparison goes at the end, in reading order.
    // Slides have no spare height, so it opens as a panel over the box.
    const onSlide = !!root.closest(".reveal");
    if (onSlide) compare.classList.add("stepper-compare-overlay");
    root.appendChild(compare);
    const btnCompare = el("button", "stepper-btn", "Compare");
    btnCompare.type = "button";
    btnCompare.hidden = true;
    if (onSlide) controls.appendChild(btnCompare);
    btnCompare.addEventListener("click", () => { compare.hidden = false; });

    let trace = null;   // { events, error }
    let step = 0;       // number of lines that have run
    let locked = false; // prediction locked in for this try
    const attempts = [];  // earlier tries: { want, result }

    function render() {
      lineEls.forEach((r) => { r.classList.remove("ran", "next", "error"); r.firstChild.textContent = ""; });
      updateLock();
      if (!trace) {
        output.textContent = "";
        varsBox.innerHTML = "";
        btnBack.disabled = true;
        btnStep.disabled = !locked;
        btnAll.disabled = !locked;
        compare.hidden = true;
        btnCompare.hidden = true;
        return;
      }
      const ev = trace.events;
      const total = ev.length - 1;            // final snapshot has line null
      const state = ev[step];
      const ranLine = step > 0 ? ev[step - 1].line : null;
      const nextLine = state.line;
      if (ranLine) lineEls[ranLine - 1].classList.add("ran");
      if (nextLine) { lineEls[nextLine - 1].classList.add("next"); lineEls[nextLine - 1].firstChild.textContent = "➜"; }

      output.textContent = state.out;
      const names = Object.keys(state.vars);
      const anyVars = ev.some((e) => Object.keys(e.vars).length > 0);
      varsLabel.hidden = !anyVars;
      varsBox.hidden = !anyVars;
      varsBox.innerHTML = "";
      if (anyVars) {
        if (names.length === 0) {
          varsBox.appendChild(el("div", "stepper-empty", "(none yet)"));
        } else {
          const table = el("table", "stepper-vars-table");
          names.forEach((n) => {
            const tr = el("tr");
            tr.appendChild(el("td", "stepper-var-name", n));
            tr.appendChild(el("td", "stepper-var-value", state.vars[n]));
            table.appendChild(tr);
          });
          varsBox.appendChild(table);
        }
      }

      const finished = step >= total;
      btnStep.disabled = finished;
      btnAll.disabled = finished;
      btnBack.disabled = step === 0;
      if (finished && trace.error) {
        if (trace.error.line) lineEls[trace.error.line - 1].classList.add("error");
        status.textContent = `Stopped with an error on line ${trace.error.line || "?"}: ` +
          `${trace.error.type}: ${trace.error.message}`;
        status.classList.add("stepper-status-error");
      } else {
        status.classList.remove("stepper-status-error");
        status.textContent = finished
          ? (onSlide ? "Finished. Press Compare to see the comparison again, or Start over to try a new prediction."
                     : "Finished. Check your prediction against the output below. To try a new prediction, press Start over.")
          : `Step ${step} of ${total}. Press Step to run the next line.`;
      }
      if (finished) showCompare(state.out); else compare.hidden = true;
      btnCompare.hidden = !finished;
    }

    async function ensureTrace() {
      if (trace) return true;
      status.textContent = "Loading Python… (the first time can take a few seconds)";
      btnStep.disabled = btnAll.disabled = true;
      btnLock.disabled = true;
      try {
        const py = await loadPython();
        py.globals.set("__stepper_src", source);
        py.globals.set("__stepper_inputs", JSON.stringify(inputs));
        const json = await py.runPythonAsync(`__stepper_trace(__stepper_src, ${MAX_STEPS}, json.loads(__stepper_inputs))`);
        trace = JSON.parse(json);
        step = 0;
        return true;
      } catch (err) {
        status.textContent = "Could not run Python here: " + err.message;
        btnStep.disabled = btnAll.disabled = !locked;
        updateLock();
        return false;
      }
    }

    btnStep.addEventListener("click", async () => {
      if (!(await ensureTrace()) || !locked) return;
      step = Math.min(step + 1, trace.events.length - 1);
      render();
    });
    btnAll.addEventListener("click", async () => {
      if (!(await ensureTrace()) || !locked) return;
      step = trace.events.length - 1;
      render();
    });
    btnBack.addEventListener("click", () => {
      if (!trace) return;
      step = Math.max(step - 1, 0);
      render();
    });
    btnReset.addEventListener("click", () => {
      const ran = trace !== null;
      if (ran) {
        // Keep this try for the copied record, then open the prediction again.
        attempts.push({
          want: cleanLines(prediction.value),
          result: lastResult ? `${lastResult.matches} of ${lastResult.n} lines match` : "stopped before the end",
        });
        locked = false;
        prediction.readOnly = false;
        root.classList.remove("stepper-locked");
      }
      trace = null;
      step = 0;
      lastResult = null;
      status.classList.remove("stepper-status-error");
      status.textContent = ran
        ? `Try ${attempts.length + 1}: change your prediction if you want to, then lock it in.`
        : (locked ? "Prediction locked in. Press Step." : START_MSG);
      render();
    });

    // --- Lock in -------------------------------------------------------
    // Unlocked: "Lock in prediction". Locked, nothing run yet: "Change" to
    // edit again. Once the program has started: locked until Start over.
    function updateLock() {
      btnLock.classList.toggle("stepper-btn-change", locked && !trace);
      if (!locked) {
        btnLock.textContent = "Lock in prediction";
        btnLock.disabled = prediction.value.trim() === "";
      } else if (!trace) {
        btnLock.textContent = "✎ Change";
        btnLock.disabled = false;
      } else {
        btnLock.textContent = "🔒 Locked in";
        btnLock.disabled = true;
      }
    }
    prediction.addEventListener("input", updateLock);
    btnLock.addEventListener("click", () => {
      if (locked) {
        if (trace) return;
        locked = false;
        prediction.readOnly = false;
        root.classList.remove("stepper-locked");
        status.textContent = START_MSG;
        render();
        prediction.focus();
        return;
      }
      if (prediction.value.trim() === "") return;
      locked = true;
      prediction.readOnly = true;
      root.classList.add("stepper-locked");
      status.textContent = "Prediction locked in. Press Step, or Change to edit it first.";
      render();
    });

    // --- Compare ---------------------------------------------------------
    function actualText(out) {
      let text = out;
      if (trace.error) {
        if (text && !text.endsWith("\n")) text += "\n";
        text += `${trace.error.type}: ${trace.error.message}`;
      }
      return text;
    }

    function cleanLines(text) {
      const ls = text.replace(/\r/g, "").split("\n").map((l) => l.replace(/\s+$/, ""));
      while (ls.length && ls[ls.length - 1] === "") ls.pop();
      return ls;
    }

    let lastResult = null;

    function showCompare(out) {
      const want = cleanLines(prediction.value);
      const got = cleanLines(actualText(out));
      const n = Math.max(want.length, got.length);
      let matches = 0;
      compare.innerHTML = "";
      const head = el("div", "stepper-compare-head");
      const list = el("div", "stepper-compare-list");
      for (let i = 0; i < n; i++) {
        const w = want[i], g = got[i];
        const row = el("div", "stepper-compare-row");
        if (w === g) {
          matches++;
          row.classList.add("match");
          row.appendChild(el("span", "stepper-compare-mark", "✓"));
          row.appendChild(el("span", "stepper-compare-text", g || " "));
        } else {
          row.classList.add("miss");
          row.appendChild(el("span", "stepper-compare-mark", "✗"));
          const pair = el("span", "stepper-compare-text");
          pair.appendChild(el("span", "stepper-compare-you",
            w === undefined ? "(you predicted no line here)" : (w || "(blank line)")));
          pair.appendChild(el("span", "stepper-compare-real",
            g === undefined ? "(the program printed no line here)" : (g || "(blank line)")));
          row.appendChild(pair);
        }
        list.appendChild(row);
      }
      head.appendChild(el("span", "stepper-label", "Your prediction vs. the output"));
      head.appendChild(el("span", "stepper-compare-score", `${matches} of ${n} lines match`));
      compare.appendChild(head);
      if (list.querySelector(".miss")) {
        compare.appendChild(el("div", "stepper-compare-key",
          "Red: what you predicted. Green: what the program printed."));
      }
      compare.appendChild(list);
      const btnCopy = el("button", "stepper-btn stepper-btn-copy", "Copy my prediction and the result");
      btnCopy.type = "button";
      btnCopy.addEventListener("click", () => copyResult(btnCopy));
      compare.appendChild(btnCopy);
      if (onSlide) {
        const btnClose = el("button", "stepper-btn", "◀ Back to the code");
        btnClose.type = "button";
        btnClose.addEventListener("click", () => { compare.hidden = true; });
        compare.appendChild(btnClose);
      }
      compare.hidden = false;
      lastResult = { want, got, matches, n };
    }

    // --- Copy --------------------------------------------------------------
    function context() {
      const path = decodeURIComponent(location.pathname);
      const mod = path.match(/module-(\d+)/);
      const les = path.match(/lesson-(\d+)/);
      const where = [];
      if (mod) where.push("Module " + Number(mod[1]));
      if (les) where.push("Lesson " + Number(les[1]));
      const lines = ["ICS3U" + (where.length ? " · " + where.join(", ") : "")];
      const slide = root.closest(".reveal .slides section");
      if (slide && window.Reveal) {
        const h = slide.querySelector("h1, h2, h3");
        const num = Reveal.getSlidePastCount() + 1;
        lines.push(`Slide ${num} of ${Reveal.getTotalSlides()}` + (h ? ": " + h.textContent.trim() : ""));
      } else {
        const title = document.querySelector("h1.title, main h1");
        let heading = null;
        const all = Array.from(document.querySelectorAll("main h2, main h3"));
        all.forEach((hd) => {
          if (hd.compareDocumentPosition(root) & Node.DOCUMENT_POSITION_FOLLOWING) heading = hd;
        });
        let t = title ? title.textContent.trim() : document.title;
        if (heading) t += " — " + heading.textContent.replace(/\s+/g, " ").trim();
        lines.push("Page: " + t);
      }
      if (root.dataset.file) lines.push("Program: " + root.dataset.file);
      lines.push("Link: " + location.href.split("#")[0]);
      return lines;
    }

    function resultText() {
      const r = lastResult;
      const tryNo = attempts.length ? ` (TRY ${attempts.length + 1})` : "";
      const lines = [
        ...context(),
        "",
        "MY PREDICTION" + tryNo,
        ...r.want,
        "",
        "ACTUAL OUTPUT",
        ...r.got,
        "",
        `RESULT${tryNo}: ${r.matches} of ${r.n} lines match`,
      ];
      attempts.forEach((a, i) => {
        lines.push("", `EARLIER TRY ${i + 1}: ${a.result}`, ...a.want);
      });
      return lines.join("\n");
    }

    function copyResult(btn) {
      const text = resultText();
      const done = () => {
        btn.textContent = "Copied ✓ Now paste it where your teacher asked";
        setTimeout(() => { btn.textContent = "Copy my prediction and the result"; }, 4000);
      };
      const fallback = () => {
        const ta = document.createElement("textarea");
        ta.value = text;
        ta.style.position = "fixed"; ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand("copy"); done(); }
        catch (e) { btn.textContent = "Could not copy: select the text and copy it yourself"; }
        ta.remove();
      };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done, fallback);
      } else {
        fallback();
      }
    }

    render();
  }

  function init() {
    document.querySelectorAll(".stepper").forEach((root) => {
      if (!root.dataset.ready) { root.dataset.ready = "1"; build(root); }
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
