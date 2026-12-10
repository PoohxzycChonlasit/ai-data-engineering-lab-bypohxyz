export function summarizeSettled(rows) {
  // TODO: validate, keep the first valid settled invoice, sum by customer,
  // and return sorted {customer, invoice_count, revenue} objects.
  throw new Error("TODO: implement summarizeSettled; see CHALLENGE.md and hints.md.");
}

export async function loadSettledSummary(db) {
  // TODO: parameterized query, await rows, summarize; wrap errors with cause.
  throw new Error("TODO: implement loadSettledSummary; see CHALLENGE.md and hints.md.");
}
