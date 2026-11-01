const test = require("node:test");
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");
const { parseReply, truncate } = require("../docs/card.js");

const fixture = fs.readFileSync(path.join(__dirname, "fixtures", "reply-bakery.txt"), "utf8");

test("parses verdict, three objections and one change", () => {
  const r = parseReply(fixture);
  assert.strictEqual(r.verdict, "Fix");
  assert.strictEqual(r.objections.length, 3);
  assert.match(r.objections[0], /^Unsupported superlative/);
  assert.match(r.change, /^Rewrite the first two lines/);
});

test("ignores the 'Not in the top 3' line and the disagreements", () => {
  const r = parseReply(fixture);
  assert.ok(!r.objections.some((o) => /Competitor/.test(o)));
  assert.ok(!/Buyer vs Risk/.test(r.change));
});

test("handles markdown headings and bold", () => {
  const r = parseReply("## **VERDICT:** **Kill**\n\n### TOP 3 OBJECTIONS\n- **One.**\n- Two.\n\n**ONE CHANGE:** Start over.");
  assert.strictEqual(r.verdict, "Kill");
  assert.deepStrictEqual(r.objections, ["One.", "Two."]);
  assert.strictEqual(r.change, "Start over.");
});

test("returns null when there is no verdict", () => {
  assert.strictEqual(parseReply("Looks fine to me."), null);
  assert.strictEqual(parseReply(""), null);
  assert.strictEqual(parseReply(undefined), null);
});

test("returns null when the verdict word is not Ship, Fix or Kill", () => {
  assert.strictEqual(parseReply("VERDICT: Maybe"), null);
});

test("caps objections at three", () => {
  const r = parseReply("VERDICT: Ship\nTOP 3 OBJECTIONS\n1. a\n2. b\n3. c\n4. d\nONE CHANGE\nx");
  assert.strictEqual(r.objections.length, 3);
});

test("truncate keeps short text and shortens long text on a word", () => {
  assert.strictEqual(truncate("short", 20), "short");
  const t = truncate("one two three four five six", 15);
  assert.ok(t.length <= 15 && t.endsWith("…"));
});

test("parses a reply with evidence and fix lines under each objection", () => {
  const text = fs.readFileSync(path.join(__dirname, "fixtures", "reply-pricing.txt"), "utf8");
  const r = parseReply(text);
  assert.strictEqual(r.verdict, "Fix");
  assert.strictEqual(r.objections.length, 3);
  assert.match(r.objections[0], /^The scope of "everything"/);
  assert.match(r.change, /^Replace "It includes everything"/);
});
