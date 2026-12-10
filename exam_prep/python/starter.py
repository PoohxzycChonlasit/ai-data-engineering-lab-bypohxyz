"""เติม TODO ตาม contract ของ P01-P04; อย่าแก้ test."""
def revenue_by_customer(rows):
    """rows: iterable of {customer, quantity, price}; return dict[str,int]. Skip invalid numeric rows."""
    raise NotImplementedError("P01 TODO: implement revenue_by_customer; see LESSON.md and hints.md.")

def clean_and_sum(rows):
    """First valid row per nonblank order_id; positive integer qty, nonnegative integer price.
    Return (dict customer->revenue, reject_count). Invalid/duplicate rows count as rejected.
    """
    raise NotImplementedError("P02 TODO: implement clean_and_sum; see LESSON.md and hints.md.")

def reconcile(actual_rows, expected_by_customer):
    """Sum valid amount by customer and return sorted [(customer, actual, expected), ...] mismatches."""
    raise NotImplementedError("P03 TODO: implement reconcile; see LESSON.md and hints.md.")

def clean_records(rows):
    """Keep first valid row per id; reject blank id/customer or invalid/nonpositive amount.
    Return (clean_list, list of reason strings), preserving source order.
    """
    raise NotImplementedError("P04 TODO: implement clean_records; see LESSON.md and hints.md.")

def daily_sales(rows, as_of):
    """45m task: see P05-45-MIN.md for the full contract."""
    raise NotImplementedError("P05 TODO: implement daily_sales; see P05-45-MIN.md and hints.md.")
