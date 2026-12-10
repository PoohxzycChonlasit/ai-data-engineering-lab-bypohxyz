import assert from "node:assert/strict";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";
const target = process.argv[2] ?? "exam_prep/js/starter.mjs";
const { summarizeSettled, loadSettledSummary } = await import(pathToFileURL(resolve(target)));

const rows = [
  { invoice: "i1", customer: "A", amount: "10", status: "settled" },
  { invoice: "i1", customer: "A", amount: 99, status: "settled" },
  { invoice: "i2", customer: "A", amount: 5, status: "settled" },
  { invoice: "i3", customer: "B", amount: "NaN", status: "settled" },
  { invoice: "i4", customer: "B", amount: 7, status: "pending" },
  { invoice: "i5", customer: "B", amount: 0, status: "settled" },
];
assert.deepEqual(summarizeSettled(rows), [
  { customer: "A", invoice_count: 2, revenue: 15 },
  { customer: "B", invoice_count: 1, revenue: 0 },
]);
assert.deepEqual(rows, [
  { invoice: "i1", customer: "A", amount: "10", status: "settled" },
  { invoice: "i1", customer: "A", amount: 99, status: "settled" },
  { invoice: "i2", customer: "A", amount: 5, status: "settled" },
  { invoice: "i3", customer: "B", amount: "NaN", status: "settled" },
  { invoice: "i4", customer: "B", amount: 7, status: "pending" },
  { invoice: "i5", customer: "B", amount: 0, status: "settled" },
]);
assert.deepEqual(summarizeSettled([]), []);
assert.deepEqual(summarizeSettled([
  { invoice: "x", customer: "A", amount: null, status: "settled" },
  { invoice: "x", customer: "A", amount: 7, status: "settled" },
  { invoice: "blank", customer: "A", amount: "  ", status: "settled" },
  { invoice: "bool", customer: "A", amount: false, status: "settled" },
  { invoice: "zero", customer: "A", amount: 0, status: "settled" },
]), [{ customer: "A", invoice_count: 2, revenue: 7 }]);
let captured;
const db = { query: async (sql, params) => { captured = [sql, params]; return rows; } };
assert.deepEqual(await loadSettledSummary(db), summarizeSettled(rows));
assert.deepEqual(captured[1], ["settled"]);
assert.equal(captured[0].includes("?"), true);
const original = new Error("offline");
await assert.rejects(() => loadSettledSummary({ query: async () => { throw original; } }),
  e => e.message === "Could not load settled orders" && e.cause === original);
console.log("PASS JavaScript transform + Node async/error checks");
