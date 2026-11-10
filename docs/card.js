/* verdict-council card logic. No network calls. Works in the browser and in Node (for tests). */
(function (root) {
  "use strict";

  var HEADINGS = /^\s*[#*_\s]*(VERDICT|TOP\s*3\s*OBJECTIONS|TOP\s*OBJECTIONS|ONE\s*CHANGE|DISAGREEMENTS)\b[^:\n]*:?\s*(.*)$/i;
  var ITEM = /^\s*(?:\d+[.)]|[-*•])\s*(.+)$/;

  function clean(s) {
    return String(s).replace(/[*_`#]+/g, "").replace(/\s+/g, " ").trim();
  }

  function normaliseHeading(h) {
    h = h.toUpperCase().replace(/\s+/g, " ");
    if (h.indexOf("TOP") === 0) return "objections";
    if (h.indexOf("ONE") === 0) return "change";
    if (h.indexOf("DISAGREE") === 0) return "disagreements";
    return "verdict";
  }

  /* Returns { verdict, objections[], change } or null when no verdict can be found. */
  function parseReply(text) {
    var sections = {};
    var current = null;
    String(text || "").split(/\r?\n/).forEach(function (line) {
      var m = line.match(HEADINGS);
      if (m) {
        current = normaliseHeading(m[1]);
        // The last occurrence wins, because seats can mention these words earlier.
        sections[current] = [];
        if (m[2]) sections[current].push(m[2]);
      } else if (current) {
        sections[current].push(line);
      }
    });
    if (!sections.verdict) return null;
    var v = sections.verdict.join(" ").match(/\b(Ship|Fix|Kill)\b/i);
    if (!v) return null;
    var verdict = v[1][0].toUpperCase() + v[1].slice(1).toLowerCase();
    var objections = [];
    (sections.objections || []).forEach(function (line) {
      var m = line.match(ITEM);
      if (m && objections.length < 3) objections.push(clean(m[1]));
    });
    var change = clean((sections.change || []).join(" "));
    return { verdict: verdict, objections: objections, change: change };
  }

  function truncate(s, n) {
    return s.length <= n ? s : s.slice(0, n - 1).replace(/\s+\S*$/, "") + "…";
  }

  var COLORS = { Ship: "#5fd38d", Fix: "#f2b84b", Kill: "#ff7b72" };

  function wrap(ctx, text, maxWidth) {
    var words = text.split(" ");
    var lines = [];
    var line = "";
    words.forEach(function (w) {
      var test = line ? line + " " + w : w;
      if (ctx.measureText(test).width > maxWidth && line) {
        lines.push(line);
        line = w;
      } else {
        line = test;
      }
    });
    if (line) lines.push(line);
    return lines;
  }

  /* Draws a 1200 x 630 card on the given canvas. */
  function drawCard(canvas, result, repoUrl) {
    var W = 1200, H = 630, pad = 64;
    canvas.width = W;
    canvas.height = H;
    var ctx = canvas.getContext("2d");
    ctx.fillStyle = "#14161a";
    ctx.fillRect(0, 0, W, H);
    ctx.textBaseline = "alphabetic";

    ctx.fillStyle = "#9aa3ad";
    ctx.font = "600 26px system-ui, sans-serif";
    ctx.fillText("COUNCIL VERDICT", pad, pad + 20);

    ctx.fillStyle = COLORS[result.verdict] || "#f2f2f2";
    ctx.font = "800 120px system-ui, sans-serif";
    ctx.fillText(result.verdict.toUpperCase(), pad, pad + 150);

    var y = pad + 215;
    ctx.fillStyle = "#f2f2f2";
    ctx.font = "500 30px system-ui, sans-serif";
    result.objections.forEach(function (o, i) {
      var lines = wrap(ctx, truncate(o, 130), W - pad * 2 - 44);
      ctx.fillStyle = "#9aa3ad";
      ctx.fillText(String(i + 1), pad, y);
      ctx.fillStyle = "#f2f2f2";
      lines.slice(0, 2).forEach(function (ln, j) {
        ctx.fillText(ln, pad + 44, y + j * 38);
      });
      y += Math.min(lines.length, 2) * 38 + 14;
    });

    if (result.change) {
      y += 8;
      ctx.fillStyle = "#9aa3ad";
      ctx.font = "600 22px system-ui, sans-serif";
      ctx.fillText("ONE CHANGE", pad, y);
      ctx.fillStyle = "#f2f2f2";
      ctx.font = "500 28px system-ui, sans-serif";
      wrap(ctx, truncate(result.change, 150), W - pad * 2).slice(0, 2).forEach(function (ln, j) {
        ctx.fillText(ln, pad, y + 38 + j * 36);
      });
    }

    ctx.fillStyle = "#9aa3ad";
    ctx.font = "500 22px system-ui, sans-serif";
    ctx.fillText(repoUrl, pad, H - 36);
  }

  var api = { parseReply: parseReply, drawCard: drawCard, truncate: truncate };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.VerdictCard = api;
})(typeof window !== "undefined" ? window : this);
