from datetime import datetime
from storage import save_data


def get_total_expenses(data):
    return sum(item["amount"] for item in data["expenses"])


def check_budget_warning(data):
    budget = data.get("monthly_budget", 0)
    if budget <= 0:
        return None

    total = get_total_expenses(data)
    ratio = total / budget

    if total > budget:
        return f"[WARNING] Monthly budget exceeded! (Rp{total:,.0f} / Rp{budget:,.0f})"
    elif ratio >= 0.8:
        percent = ratio * 100
        return f"[WARNING] You have used {percent:.1f}% of your monthly budget (Rp{total:,.0f} / Rp{budget:,.0f})."
    return None


def add_expense(data, amount, category, description, filepath="expenses.json"):
    existing_ids = [item["id"] for item in data["expenses"]]
    next_id = max(existing_ids, default=0) + 1

    expense = {
        "id": next_id,
        "amount": amount,
        "category": category.capitalize(),
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    data["expenses"].append(expense)
    save_data(data, filepath)

    messages = [
        f"Added expense #{next_id}: Rp{amount:,.0f} [{expense['category']}] - {description}"
    ]
    warning = check_budget_warning(data)
    if warning:
        messages.append(warning)

    return "\n".join(messages)


def list_expenses(data):
    expenses = data["expenses"]
    if not expenses:
        return "No expenses recorded yet."

    lines = [
        f"{'ID':<4} | {'Date':<10} | {'Category':<12} | {'Amount':>12} | Description",
        "-" * 65
    ]
    for item in expenses:
        amount_str = f"Rp{item['amount']:,.0f}"
        lines.append(
            f"{item['id']:<4} | {item['date']:<10} | {item['category']:<12} | {amount_str:>12} | {item['description']}"
        )

    lines.append("-" * 65)
    lines.append(f"Total Expenses: Rp{get_total_expenses(data):,.0f}")
    if data["monthly_budget"] > 0:
        lines.append(f"Monthly Budget: Rp{data['monthly_budget']:,.0f}")

    return "\n".join(lines)


def delete_expense(data, expense_id, filepath="expenses.json"):
    for idx, item in enumerate(data["expenses"]):
        if item["id"] == expense_id:
            removed = data["expenses"].pop(idx)
            save_data(data, filepath)
            return f"Deleted expense #{expense_id} ({removed['description']} - Rp{removed['amount']:,.0f})."

    return f"Error: Expense with ID #{expense_id} not found."


def set_budget(data, amount, filepath="expenses.json"):
    data["monthly_budget"] = amount
    save_data(data, filepath)

    messages = [f"Monthly budget set to Rp{amount:,.0f}."]
    warning = check_budget_warning(data)
    if warning:
        messages.append(warning)

    return "\n".join(messages)


def split_bill(total_amount, people):
    per_person = total_amount / people
    return (
        f"Split Bill Result:\n"
        f"  Total Amount : Rp{total_amount:,.0f}\n"
        f"  People       : {people}\n"
        f"  Each Pays    : Rp{per_person:,.2f}"
    )


def category_summary(data):
    expenses = data["expenses"]
    if not expenses:
        return "No expenses recorded yet."

    totals = {}
    for item in expenses:
        cat = item["category"]
        totals[cat] = totals.get(cat, 0) + item["amount"]

    grand_total = get_total_expenses(data)
    lines = [
        f"{'Category':<15} | {'Total':>14} | {'Share':>7}",
        "-" * 42
    ]
    for cat, total in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        share = (total / grand_total) * 100
        amount_str = f"Rp{total:,.0f}"
        lines.append(f"{cat:<15} | {amount_str:>14} | {share:>6.1f}%")

    lines.append("-" * 42)
    lines.append(f"{'TOTAL':<15} | {'Rp' + f'{grand_total:,.0f}':>14} |  100.0%")
    return "\n".join(lines)