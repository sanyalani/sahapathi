#!/usr/bin/env node
/* Tests the reference player's pure core (extracted from index.html between
   CORE markers) against the golden example and a synthetic text-only
   package. Run: node player/test_player.js  (exit 1 on any failure) */
"use strict";
const fs = require("fs"), path = require("path"), assert = require("assert");
const root = path.join(__dirname, "..");
const html = fs.readFileSync(path.join(__dirname, "index.html"), "utf8");
const core = html.split("/*CORE-BEGIN")[1].split("/*CORE-END*/")[0]
  .replace(/^[^\n]*\n/, "");
const { stripPunct, lookupGloss, flattenTimings, wordAtTime, parseText, fmtTime } =
  eval(core + ";({stripPunct,lookupGloss,flattenTimings,wordAtTime,parseText,fmtTime})");

let n = 0; const ok = (cond, msg) => { assert(cond, msg); n++; };

/* No network, no dependencies: the page must work offline from disk. */
ok(!/https?:\/\//.test(html), "player references no external URL");
ok(!/<script[^>]+src=|<link[^>]+href=/.test(html), "no external script/style");

/* Golden example: Parineeta Ch.1 (timings present, audio not committed). */
const ex = path.join(root, "examples/parineeta-chapter-1");
const timings = JSON.parse(fs.readFileSync(path.join(ex, "timings.json"), "utf8"));
const glossary = JSON.parse(fs.readFileSync(path.join(ex, "glossary.json"), "utf8")).words;
const words = flattenTimings(timings);
ok(words.length > 1000, `flattened ${words.length} timed words`);
ok(words.every((w, i) => i === 0 || w.start >= words[i - 1].start),
   "word starts monotonic (binary search precondition)");
ok(words[words.length - 1].end <= timings.duration + 0.5, "last word within duration");
ok(wordAtTime(words, -1) === -1, "before first word -> -1");
ok(wordAtTime(words, words[500].start) === 500, "exact start -> that word");
ok(wordAtTime(words, words[500].start + 0.001) >= 500, "just after start");
ok(wordAtTime(words, timings.duration + 10) === words.length - 1, "past end -> last");

/* Gloss lookup: exact, punctuation-stripped, and inflected (lemma prefix). */
const someKey = Object.keys(glossary)[0];
ok(lookupGloss(someKey + "।", glossary).key === someKey, "punctuation stripped");
ok(lookupGloss(someKey + "ের", glossary).key === someKey, "inflected -> lemma key");
ok(lookupGloss("zzzznotaword", glossary) === null, "unknown word -> null");
const glossed = words.filter(w => lookupGloss(w.text, glossary)).length;
ok(glossed / words.length > 0.05,
   `gloss coverage ${(100 * glossed / words.length).toFixed(1)}% of tokens tappable`);

/* Text-only package path (EXP-000 pilot state): parse text.txt paragraphs. */
const paras = parseText(fs.readFileSync(path.join(ex, "text.txt"), "utf8"));
ok(paras.length > 5 && paras.flat().length > 1000, "text.txt -> paragraphs/words");
ok(parseText("¡Hola, mundo!\n\n¿Que tal?").length === 2, "spanish paragraphs");
ok(stripPunct("¿Que") === "Que" && stripPunct("mundo!") === "mundo", "es punct");
ok(fmtTime(595.889) === "9:55" && fmtTime(0) === "0:00", "clock format");

console.log(`PASS player core: ${n} checks, ${words.length} timed words, ` +
            `${glossed} glossed tokens (${(100 * glossed / words.length).toFixed(1)}%)`);
