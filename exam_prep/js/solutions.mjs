export function summarizeSettled(rows) {
  const invoices = new Set();
  const totals = new Map();
  for (const row of rows) {
    if (row === null || typeof row !== "object") continue;
    const rawAmount = row.amount;
    const amount = typeof rawAmount === "number" ? rawAmount
      : typeof rawAmount === "string" && rawAmount.trim() !== "" ? Number(rawAmount)
      : Number.NaN;
    if (typeof row.invoice !== "string" || row.invoice.trim() === ""
      || typeof row.customer !== "string" || row.customer.trim() === ""
      || row.status !== "settled" || !Number.isFinite(amount) || amount < 0) continue;
    if (invoices.has(row.invoice)) continue;
    invoices.add(row.invoice);
    const group = totals.get(row.customer) ?? { customer: row.customer, invoice_count: 0, revenue: 0 };
    group.invoice_count += 1;
    group.revenue += amount;
    totals.set(row.customer, group);
  }
  return [...totals.values()].sort((a, b) => a.customer.localeCompare(b.customer));
}

export async function loadSettledSummary(db) {
  const sql = "SELECT invoice, customer, amount, status FROM orders WHERE status = ?";
  try {
    const rows = await db.query(sql, ["settled"]);
    return summarizeSettled(rows);
  } catch (error) {
    throw new Error("Could not load settled orders", { cause: error });
  }
}
