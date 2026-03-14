"""
Tronix AI — api/main.py
Full ERPNext DB access with ERPNext role/user permission enforcement.
Includes Task Management (Employee Task, Task KPI Summary) integration.
"""

import json
import frappe
from frappe import _


# ─────────────────────────────────────────────────────────────────
# AI Provider
# ─────────────────────────────────────────────────────────────────
def _get_provider():
    settings = frappe.get_single("Tronix AI Settings")
    provider = (settings.ai_provider or "Groq (Free)").lower()
    if "claude" in provider:
        import anthropic
        api_key = frappe.utils.password.get_decrypted_password(
            "Tronix AI Settings", "Tronix AI Settings", "claude_api_key"
        )
        if not api_key:
            frappe.throw(_("Please configure your Anthropic API key in Tronix AI Settings."))
        model = settings.claude_model or "claude-haiku-4-5-20251001"
        return "claude", model, anthropic.Anthropic(api_key=api_key)
    else:
        from groq import Groq
        api_key = frappe.utils.password.get_decrypted_password(
            "Tronix AI Settings", "Tronix AI Settings", "groq_api_key"
        )
        if not api_key:
            frappe.throw(_("Please configure your Groq API key in Tronix AI Settings."))
        model = settings.groq_model or "llama-3.3-70b-versatile"
        return "groq", model, Groq(api_key=api_key)


def _ai_complete(system, messages, max_tokens=2000):
    provider, model, client = _get_provider()
    if provider == "claude":
        resp = client.messages.create(
            model=model, max_tokens=max_tokens, system=system, messages=messages,
        )
        return resp.content[0].text
    else:
        resp = client.chat.completions.create(
            model=model, max_tokens=max_tokens,
            messages=[{"role": "system", "content": system}] + messages,
        )
        return resp.choices[0].message.content


# ─────────────────────────────────────────────────────────────────
# DB helpers
# ─────────────────────────────────────────────────────────────────
def _q(sql, values=None):
    try:
        return frappe.db.sql(sql, values or [], as_dict=True)
    except Exception as e:
        frappe.log_error(str(e), "Tronix AI DB")
        return []


def _v(rows, key, default=0):
    return rows[0][key] if rows and rows[0].get(key) is not None else default


def _clean(rows):
    result = []
    for r in rows:
        d = {}
        for k, v in r.items():
            d[k] = str(v) if hasattr(v, 'isoformat') else ("" if v is None else v)
        result.append(d)
    return result


# ─────────────────────────────────────────────────────────────────
# User permission info
# ─────────────────────────────────────────────────────────────────
def _get_user_info():
    user = frappe.session.user
    roles = frappe.get_roles(user)
    employee = frappe.db.get_value(
        "Employee", {"user_id": user},
        ["name", "employee_name", "department", "designation"], as_dict=True
    )
    emp_name = employee.get("name") if employee else None
    salesperson = None
    if emp_name:
        salesperson = frappe.db.get_value("Sales Person", {"employee": emp_name}, "name")

    return {
        "user": user,
        "roles": roles,
        "employee": employee,
        "emp_name": emp_name,
        "salesperson": salesperson,
        "is_system_manager":    "System Manager" in roles,
        "is_hr_manager":        any(r in roles for r in ["HR Manager", "HR User"]),
        "is_sales_manager":     any(r in roles for r in ["Sales Manager", "Sales Master Manager"]),
        "is_purchase_manager":  any(r in roles for r in ["Purchase Manager", "Purchase Master Manager"]),
        "is_accounts_manager":  any(r in roles for r in ["Accounts Manager", "Accounts User"]),
        "is_stock_manager":     any(r in roles for r in ["Stock Manager", "Stock User"]),
    }


# ─────────────────────────────────────────────────────────────────
# Full data fetch — respects ERPNext permissions
# ─────────────────────────────────────────────────────────────────
def _get_full_data(ui=None):
    if ui is None:
        ui = _get_user_info()

    today = frappe.utils.today()
    ms = frappe.utils.get_first_day(today)   # month start
    currency = frappe.db.get_single_value("Global Defaults", "default_currency") or "USD"
    company = frappe.defaults.get_user_default("company") or ""
    full = ui["is_system_manager"]
    emp = ui["emp_name"]
    sp = ui["salesperson"]
    user = ui["user"]

    d = {"currency": currency, "company": company, "as_of": str(today),
         "month": str(ms)[:7], "user": user, "roles": ui["roles"]}

    # ── SALES ─────────────────────────────────────────────────────
    can_all_sales = full or ui["is_sales_manager"]

    so = _q(f"""
        SELECT name, customer, transaction_date, delivery_date,
               grand_total, status, currency, owner
        FROM `tabSales Order` WHERE docstatus=1
        {'' if can_all_sales else ('AND sales_person=%s' if sp else 'AND owner=%s')}
        ORDER BY transaction_date DESC LIMIT 200
    """, [] if can_all_sales else [sp or user])

    si = _q(f"""
        SELECT name, customer, posting_date, due_date,
               grand_total, outstanding_amount, status, currency
        FROM `tabSales Invoice` WHERE docstatus=1
        {'' if (can_all_sales or ui["is_accounts_manager"]) else 'AND owner=%s'}
        ORDER BY posting_date DESC LIMIT 200
    """, [] if (can_all_sales or ui["is_accounts_manager"]) else [user])

    qt = _q(f"""
        SELECT name, party_name, transaction_date, valid_till,
               grand_total, status, currency
        FROM `tabQuotation` WHERE docstatus=1
        {'' if can_all_sales else 'AND owner=%s'}
        ORDER BY transaction_date DESC LIMIT 200
    """, [] if can_all_sales else [user])

    cust = _q("SELECT name, customer_name, customer_type, customer_group, territory, mobile_no, email_id FROM `tabCustomer` WHERE disabled=0 ORDER BY customer_name LIMIT 500")

    d["sales_orders"] = _clean(so)
    d["quotations"] = _clean(qt)
    d["sales_invoices"] = _clean(si)
    d["customers"] = _clean(cust)
    d["sales_summary"] = {
        "so_total": len(so), "so_open": len([x for x in so if x.get("status") not in ["Completed","Cancelled","Closed"]]),
        "so_overdue": len([x for x in so if x.get("delivery_date") and str(x.get("delivery_date","")) < str(today) and x.get("status") not in ["Completed","Cancelled","Closed"]]),
        "so_value": sum(float(x.get("grand_total") or 0) for x in so),
        "si_total": len(si), "si_unpaid": len([x for x in si if float(x.get("outstanding_amount") or 0) > 0]),
        "si_unpaid_value": sum(float(x.get("outstanding_amount") or 0) for x in si),
        "si_overdue": len([x for x in si if float(x.get("outstanding_amount") or 0) > 0 and str(x.get("due_date","")) < str(today)]),
        "si_this_month": len([x for x in si if str(x.get("posting_date","")) >= str(ms)]),
        "si_this_month_value": sum(float(x.get("grand_total") or 0) for x in si if str(x.get("posting_date","")) >= str(ms)),
        "qt_open": len([x for x in qt if x.get("status") == "Open"]),
        "customers_total": len(cust),
        "customers_new": len([x for x in cust if str(x.get("creation","")) >= str(ms)]),
    }

    # ── PURCHASE ──────────────────────────────────────────────────
    can_all_pur = full or ui["is_purchase_manager"]

    po = _q(f"""
        SELECT name, supplier, transaction_date, schedule_date,
               grand_total, status, currency
        FROM `tabPurchase Order` WHERE docstatus=1
        {'' if can_all_pur else 'AND owner=%s'}
        ORDER BY transaction_date DESC LIMIT 200
    """, [] if can_all_pur else [user])

    pi = _q(f"""
        SELECT name, supplier, posting_date, due_date,
               grand_total, outstanding_amount, status, currency
        FROM `tabPurchase Invoice` WHERE docstatus=1
        {'' if (can_all_pur or ui["is_accounts_manager"]) else 'AND owner=%s'}
        ORDER BY posting_date DESC LIMIT 200
    """, [] if (can_all_pur or ui["is_accounts_manager"]) else [user])

    supp = _q("SELECT name, supplier_name, supplier_type, supplier_group, country, mobile_no, email_id FROM `tabSupplier` WHERE disabled=0 ORDER BY supplier_name LIMIT 500") if can_all_pur else []

    d["purchase_orders"] = _clean(po)
    d["purchase_invoices"] = _clean(pi)
    d["suppliers"] = _clean(supp)
    d["purchase_summary"] = {
        "po_total": len(po), "po_open": len([x for x in po if x.get("status") not in ["Completed","Cancelled","Closed"]]),
        "po_value": sum(float(x.get("grand_total") or 0) for x in po),
        "pi_unpaid": len([x for x in pi if float(x.get("outstanding_amount") or 0) > 0]),
        "pi_unpaid_value": sum(float(x.get("outstanding_amount") or 0) for x in pi),
    }

    # ── INVENTORY ─────────────────────────────────────────────────
    can_stock = full or ui["is_stock_manager"]
    stock = _q("""
        SELECT b.item_code, i.item_name, b.warehouse,
               b.actual_qty, b.reorder_level, b.stock_value, i.stock_uom
        FROM `tabBin` b JOIN `tabItem` i ON i.name=b.item_code
        WHERE i.disabled=0 ORDER BY b.stock_value DESC LIMIT 500
    """) if can_stock else []

    d["inventory"] = _clean(stock)
    d["inventory_summary"] = {
        "total_items": len(stock),
        "total_value": sum(float(x.get("stock_value") or 0) for x in stock),
        "low_stock": len([x for x in stock if float(x.get("actual_qty") or 0) <= float(x.get("reorder_level") or 0) and float(x.get("reorder_level") or 0) > 0]),
    }

    # ── EMPLOYEES ─────────────────────────────────────────────────
    can_hr = full or ui["is_hr_manager"]
    if can_hr:
        emps = _q("SELECT name, employee_name, designation, department, date_of_joining, company_email, gender, branch FROM `tabEmployee` WHERE status='Active' ORDER BY employee_name LIMIT 500")
        on_leave = _q("SELECT employee, employee_name, leave_type, from_date, to_date FROM `tabLeave Application` WHERE docstatus=1 AND from_date<=%s AND to_date>=%s", [today, today])
        leave_hist = _q("SELECT employee, employee_name, leave_type, from_date, to_date, total_leave_days, status FROM `tabLeave Application` WHERE docstatus=1 ORDER BY from_date DESC LIMIT 200")
    elif emp:
        emps = _q("SELECT name, employee_name, designation, department, date_of_joining, company_email, gender FROM `tabEmployee` WHERE name=%s", [emp])
        on_leave = _q("SELECT employee, employee_name, leave_type, from_date, to_date FROM `tabLeave Application` WHERE docstatus=1 AND employee=%s AND from_date<=%s AND to_date>=%s", [emp, today, today])
        leave_hist = _q("SELECT employee, employee_name, leave_type, from_date, to_date, total_leave_days FROM `tabLeave Application` WHERE docstatus=1 AND employee=%s ORDER BY from_date DESC LIMIT 20", [emp])
    else:
        emps, on_leave, leave_hist = [], [], []

    d["employees"] = _clean(emps)
    d["employees_on_leave"] = _clean(on_leave)
    d["leave_history"] = _clean(leave_hist)
    d["hr_summary"] = {
        "total_active": len(emps),
        "on_leave_today": len(on_leave),
        "departments": list(set(e.get("department","") for e in emps if e.get("department"))),
        "new_this_month": len([e for e in emps if str(e.get("date_of_joining","")) >= str(ms)]),
    }

    # ── PAYMENTS ──────────────────────────────────────────────────
    can_acc = full or ui["is_accounts_manager"]
    pay_in = _q("SELECT name, party, posting_date, paid_amount, currency, mode_of_payment FROM `tabPayment Entry` WHERE docstatus=1 AND payment_type='Receive' ORDER BY posting_date DESC LIMIT 200") if can_acc else []
    pay_out = _q("SELECT name, party, posting_date, paid_amount, currency, mode_of_payment FROM `tabPayment Entry` WHERE docstatus=1 AND payment_type='Pay' ORDER BY posting_date DESC LIMIT 200") if can_acc else []

    d["payments_received"] = _clean(pay_in)
    d["payments_made"] = _clean(pay_out)
    d["payments_summary"] = {
        "received_this_month": sum(float(x.get("paid_amount") or 0) for x in pay_in if str(x.get("posting_date","")) >= str(ms)),
        "paid_this_month": sum(float(x.get("paid_amount") or 0) for x in pay_out if str(x.get("posting_date","")) >= str(ms)),
    }

    # ── TASKS ─────────────────────────────────────────────────────
    try:
        can_tasks = full or ui["is_hr_manager"] or ui["is_sales_manager"]
        if can_tasks:
            tasks = _q("""
                SELECT name, task_title, status, priority, assigned_to,
                       assigned_to_name, assigned_to_department, assigned_by_name,
                       due_date, completed_on, completion_percentage,
                       is_overdue, overdue_days, quality_score, on_time, category
                FROM `tabEmployee Task`
                ORDER BY due_date ASC LIMIT 500
            """)
        elif emp:
            tasks = _q("""
                SELECT name, task_title, status, priority, assigned_to,
                       assigned_to_name, assigned_to_department, assigned_by_name,
                       due_date, completed_on, completion_percentage,
                       is_overdue, overdue_days, quality_score, on_time, category
                FROM `tabEmployee Task`
                WHERE assigned_to=%s OR owner=%s
                ORDER BY due_date ASC LIMIT 100
            """, [emp, user])
        else:
            tasks = []

        d["tasks"] = _clean(tasks)
        d["tasks_summary"] = {
            "total": len(tasks),
            "completed": len([t for t in tasks if t.get("status") == "Completed"]),
            "in_progress": len([t for t in tasks if t.get("status") == "In Progress"]),
            "pending": len([t for t in tasks if t.get("status") == "Pending"]),
            "overdue": len([t for t in tasks if t.get("is_overdue") == 1]),
            "on_time": len([t for t in tasks if t.get("on_time") == 1]),
            "completion_rate": round(len([t for t in tasks if t.get("status") == "Completed"]) / len(tasks) * 100, 1) if tasks else 0,
        }
    except Exception as e:
        frappe.log_error(str(e), "Tronix AI Tasks")
        d["tasks"] = []
        d["tasks_summary"] = {}

    # ── KPI ───────────────────────────────────────────────────────
    try:
        can_kpi = full or ui["is_hr_manager"]
        if can_kpi:
            kpis = _q("""
                SELECT name, employee, employee_name, department, period,
                       kpi_score, total_tasks, completed_tasks, on_time_tasks,
                       overdue_tasks, completion_rate, on_time_rate,
                       avg_quality_rating, quality_score_100,
                       task_kpi_score, task_kpi_grade, task_kpi_rating,
                       sales_target, actual_sales, target_achievement,
                       sales_kpi_score, sales_kpi_grade, manager_notes
                FROM `tabTask KPI Summary`
                ORDER BY period DESC LIMIT 500
            """)
        elif emp:
            kpis = _q("""
                SELECT name, employee, employee_name, department, period,
                       kpi_score, total_tasks, completed_tasks, on_time_tasks,
                       overdue_tasks, completion_rate, on_time_rate,
                       avg_quality_rating, quality_score_100,
                       task_kpi_score, task_kpi_grade, task_kpi_rating,
                       sales_target, actual_sales, target_achievement,
                       sales_kpi_score, sales_kpi_grade, manager_notes
                FROM `tabTask KPI Summary`
                WHERE employee=%s
                ORDER BY period DESC LIMIT 24
            """, [emp])
        else:
            kpis = []

        d["kpi_reports"] = _clean(kpis)
        d["kpi_summary"] = {
            "total": len(kpis),
            "avg_score": round(sum(float(k.get("kpi_score") or 0) for k in kpis) / len(kpis), 2) if kpis else 0,
            "top_performers": sorted(kpis, key=lambda x: float(x.get("kpi_score") or 0), reverse=True)[:5],
            "departments": list(set(k.get("department","") for k in kpis if k.get("department"))),
        }
    except Exception as e:
        frappe.log_error(str(e), "Tronix AI KPI")
        d["kpi_reports"] = []
        d["kpi_summary"] = {}

    return d


# ─────────────────────────────────────────────────────────────────
# Build AI context string from data
# ─────────────────────────────────────────────────────────────────
def _build_context(d):
    c = d.get("currency", "")
    f = lambda v: f"{c} {float(v or 0):,.2f}"
    L = []

    L += [
        f"COMPANY: {d.get('company')} | DATE: {d.get('as_of')} | CURRENCY: {c}",
        f"USER: {d.get('user')} | ROLES: {', '.join(d.get('roles', []))}",
        "",
    ]

    # Sales summary + records
    ss = d.get("sales_summary", {})
    L += [
        "=== SALES ===",
        f"Sales Orders: {ss.get('so_total',0)} total | Open: {ss.get('so_open',0)} | Overdue: {ss.get('so_overdue',0)} | Value: {f(ss.get('so_value',0))}",
        f"Sales Invoices: {ss.get('si_total',0)} total | Unpaid: {ss.get('si_unpaid',0)} ({f(ss.get('si_unpaid_value',0))}) | Overdue: {ss.get('si_overdue',0)} | This Month: {ss.get('si_this_month',0)} ({f(ss.get('si_this_month_value',0))})",
        f"Quotations: Open: {ss.get('qt_open',0)}",
        f"Customers: {ss.get('customers_total',0)} total | New This Month: {ss.get('customers_new',0)}",
    ]
    if d.get("customers"):
        L.append("\nCUSTOMER LIST:")
        for x in d["customers"]:
            L.append(f"  {x.get('customer_name')} (ID:{x.get('name')}) | Type:{x.get('customer_type','')} | Territory:{x.get('territory','')} | Mobile:{x.get('mobile_no','')} | Email:{x.get('email_id','')}")
    if d.get("sales_orders"):
        L.append("\nSALES ORDERS:")
        for x in d["sales_orders"]:
            L.append(f"  {x.get('name')} | Customer:{x.get('customer')} | Date:{x.get('transaction_date')} | Amount:{f(x.get('grand_total',0))} | Status:{x.get('status')} | Delivery:{x.get('delivery_date','')}")
    if d.get("sales_invoices"):
        L.append("\nSALES INVOICES:")
        for x in d["sales_invoices"]:
            L.append(f"  {x.get('name')} | Customer:{x.get('customer')} | Date:{x.get('posting_date')} | Amount:{f(x.get('grand_total',0))} | Outstanding:{f(x.get('outstanding_amount',0))} | Due:{x.get('due_date','')}")
    if d.get("quotations"):
        L.append("\nQUOTATIONS:")
        for x in d["quotations"]:
            L.append(f"  {x.get('name')} | Customer:{x.get('party_name')} | Date:{x.get('transaction_date')} | Amount:{f(x.get('grand_total',0))} | Status:{x.get('status')} | Valid:{x.get('valid_till','')}")

    # Purchase
    ps = d.get("purchase_summary", {})
    L += [
        "\n=== PURCHASE ===",
        f"Purchase Orders: {ps.get('po_total',0)} total | Open: {ps.get('po_open',0)} | Value: {f(ps.get('po_value',0))}",
        f"Purchase Invoices: Unpaid: {ps.get('pi_unpaid',0)} ({f(ps.get('pi_unpaid_value',0))})",
    ]
    if d.get("suppliers"):
        L.append("\nSUPPLIER LIST:")
        for x in d["suppliers"]:
            L.append(f"  {x.get('supplier_name')} (ID:{x.get('name')}) | Type:{x.get('supplier_type','')} | Country:{x.get('country','')} | Mobile:{x.get('mobile_no','')} | Email:{x.get('email_id','')}")
    if d.get("purchase_orders"):
        L.append("\nPURCHASE ORDERS:")
        for x in d["purchase_orders"]:
            L.append(f"  {x.get('name')} | Supplier:{x.get('supplier')} | Date:{x.get('transaction_date')} | Amount:{f(x.get('grand_total',0))} | Status:{x.get('status')} | Due:{x.get('schedule_date','')}")
    if d.get("purchase_invoices"):
        L.append("\nPURCHASE INVOICES:")
        for x in d["purchase_invoices"]:
            L.append(f"  {x.get('name')} | Supplier:{x.get('supplier')} | Date:{x.get('posting_date')} | Amount:{f(x.get('grand_total',0))} | Outstanding:{f(x.get('outstanding_amount',0))} | Due:{x.get('due_date','')}")

    # Inventory
    iv = d.get("inventory_summary", {})
    L += [
        "\n=== INVENTORY ===",
        f"Stock: {iv.get('total_items',0)} items | Value: {f(iv.get('total_value',0))} | Low Stock: {iv.get('low_stock',0)}",
    ]
    if d.get("inventory"):
        L.append("\nSTOCK ITEMS:")
        for x in d["inventory"]:
            low = " *** LOW STOCK ***" if float(x.get("actual_qty") or 0) <= float(x.get("reorder_level") or 0) and float(x.get("reorder_level") or 0) > 0 else ""
            L.append(f"  {x.get('item_name')} (Code:{x.get('item_code')}) | Warehouse:{x.get('warehouse')} | Qty:{x.get('actual_qty')} {x.get('stock_uom','')} | Reorder:{x.get('reorder_level',0)} | Value:{f(x.get('stock_value',0))}{low}")

    # HR
    hr = d.get("hr_summary", {})
    L += [
        "\n=== EMPLOYEES ===",
        f"Active: {hr.get('total_active',0)} | On Leave Today: {hr.get('on_leave_today',0)} | New This Month: {hr.get('new_this_month',0)}",
        f"Departments: {', '.join(hr.get('departments',[]))}",
    ]
    if d.get("employees"):
        L.append("\nEMPLOYEE LIST:")
        for x in d["employees"]:
            L.append(f"  {x.get('employee_name')} (ID:{x.get('name')}) | Dept:{x.get('department','')} | Designation:{x.get('designation','')} | Joined:{x.get('date_of_joining','')} | Email:{x.get('company_email','')}")
    if d.get("employees_on_leave"):
        L.append("\nON LEAVE TODAY:")
        for x in d["employees_on_leave"]:
            L.append(f"  {x.get('employee_name')} | Type:{x.get('leave_type')} | From:{x.get('from_date')} To:{x.get('to_date')}")

    # Payments
    pm = d.get("payments_summary", {})
    L += [
        "\n=== PAYMENTS ===",
        f"Received This Month: {f(pm.get('received_this_month',0))} | Paid This Month: {f(pm.get('paid_this_month',0))}",
    ]
    if d.get("payments_received"):
        L.append("\nPAYMENTS RECEIVED:")
        for x in d["payments_received"]:
            L.append(f"  {x.get('name')} | From:{x.get('party')} | Date:{x.get('posting_date')} | Amount:{f(x.get('paid_amount',0))} | Mode:{x.get('mode_of_payment','')}")
    if d.get("payments_made"):
        L.append("\nPAYMENTS MADE:")
        for x in d["payments_made"]:
            L.append(f"  {x.get('name')} | To:{x.get('party')} | Date:{x.get('posting_date')} | Amount:{f(x.get('paid_amount',0))} | Mode:{x.get('mode_of_payment','')}")

    # Tasks
    ts = d.get("tasks_summary", {})
    if ts:
        L += [
            "\n=== TASK MANAGEMENT ===",
            f"Total:{ts.get('total',0)} | Completed:{ts.get('completed',0)} | In Progress:{ts.get('in_progress',0)} | Pending:{ts.get('pending',0)} | Overdue:{ts.get('overdue',0)} | On Time:{ts.get('on_time',0)} | Rate:{ts.get('completion_rate',0)}%",
        ]
        if d.get("tasks"):
            L.append("\nTASK LIST:")
            for x in d["tasks"]:
                L.append(f"  {x.get('task_title')} | Assigned To:{x.get('assigned_to_name','')} | Dept:{x.get('assigned_to_department','')} | Status:{x.get('status')} | Priority:{x.get('priority','')} | Due:{x.get('due_date','')} | Done:{x.get('completion_percentage',0)}% | Overdue:{'Yes' if x.get('is_overdue') else 'No'} | Quality:{x.get('quality_score','')}")

    # KPI
    ks = d.get("kpi_summary", {})
    if ks:
        L += [
            "\n=== KPI REPORTS ===",
            f"Total:{ks.get('total',0)} | Avg Score:{ks.get('avg_score',0)}",
        ]
        if d.get("kpi_reports"):
            L.append("\nKPI DETAILS:")
            for x in d["kpi_reports"]:
                L.append(f"  {x.get('employee_name')} | Dept:{x.get('department','')} | Period:{x.get('period','')} | KPI:{x.get('kpi_score','')} | Grade:{x.get('task_kpi_grade','')} ({x.get('task_kpi_rating','')}) | Tasks:{x.get('completed_tasks','')}/{x.get('total_tasks','')} | Completion:{x.get('completion_rate','')}% | OnTime:{x.get('on_time_rate','')}% | Quality:{x.get('avg_quality_rating','')} | Sales Target:{f(x.get('sales_target',0))} | Actual:{f(x.get('actual_sales',0))} | Achievement:{x.get('target_achievement','')}% | Sales Grade:{x.get('sales_kpi_grade','')} | Notes:{x.get('manager_notes','')}")

    return "\n".join(L)


# ─────────────────────────────────────────────────────────────────
# Summary snapshot for analytics dashboard
# ─────────────────────────────────────────────────────────────────
def _get_live_data():
    today = frappe.utils.today()
    ms = frappe.utils.get_first_day(today)
    currency = frappe.db.get_single_value("Global Defaults", "default_currency") or "USD"

    def qv(sql, vals=None): return _q(sql, vals or [])

    so_m  = qv("SELECT COUNT(*) c, IFNULL(SUM(grand_total),0) t FROM `tabSales Order` WHERE docstatus=1 AND transaction_date>=%s", [ms])
    so_o  = qv("SELECT COUNT(*) c, IFNULL(SUM(grand_total),0) t FROM `tabSales Order` WHERE docstatus=1 AND status NOT IN ('Completed','Cancelled','Closed')")
    so_ov = qv("SELECT COUNT(*) c FROM `tabSales Order` WHERE docstatus=1 AND delivery_date<%s AND status NOT IN ('Completed','Cancelled','Closed')", [today])
    qt_m  = qv("SELECT COUNT(*) c, IFNULL(SUM(grand_total),0) t FROM `tabQuotation` WHERE docstatus=1 AND transaction_date>=%s", [ms])
    qt_o  = qv("SELECT COUNT(*) c FROM `tabQuotation` WHERE docstatus=1 AND status='Open'")
    si_m  = qv("SELECT COUNT(*) c, IFNULL(SUM(grand_total),0) t FROM `tabSales Invoice` WHERE docstatus=1 AND posting_date>=%s", [ms])
    si_y  = qv("SELECT COUNT(*) c, IFNULL(SUM(grand_total),0) t FROM `tabSales Invoice` WHERE docstatus=1 AND YEAR(posting_date)=YEAR(%s)", [today])
    si_u  = qv("SELECT COUNT(*) c, IFNULL(SUM(outstanding_amount),0) t FROM `tabSales Invoice` WHERE docstatus=1 AND outstanding_amount>0")
    si_ov = qv("SELECT COUNT(*) c, IFNULL(SUM(outstanding_amount),0) t FROM `tabSales Invoice` WHERE docstatus=1 AND outstanding_amount>0 AND due_date<%s", [today])
    po_m  = qv("SELECT COUNT(*) c, IFNULL(SUM(grand_total),0) t FROM `tabPurchase Order` WHERE docstatus=1 AND transaction_date>=%s", [ms])
    po_o  = qv("SELECT COUNT(*) c, IFNULL(SUM(grand_total),0) t FROM `tabPurchase Order` WHERE docstatus=1 AND status NOT IN ('Completed','Cancelled','Closed')")
    pi_m  = qv("SELECT COUNT(*) c, IFNULL(SUM(grand_total),0) t FROM `tabPurchase Invoice` WHERE docstatus=1 AND posting_date>=%s", [ms])
    pi_u  = qv("SELECT COUNT(*) c, IFNULL(SUM(outstanding_amount),0) t FROM `tabPurchase Invoice` WHERE docstatus=1 AND outstanding_amount>0")
    st_v  = qv("SELECT IFNULL(SUM(stock_value),0) t FROM `tabBin`")
    ls    = qv("SELECT COUNT(*) c FROM `tabBin` WHERE actual_qty<=reorder_level AND reorder_level>0")
    ti    = qv("SELECT COUNT(*) c FROM `tabItem` WHERE disabled=0 AND is_stock_item=1")
    tc    = qv("SELECT COUNT(*) c FROM `tabCustomer` WHERE disabled=0")
    nc    = qv("SELECT COUNT(*) c FROM `tabCustomer` WHERE disabled=0 AND creation>=%s", [ms])
    ts    = qv("SELECT COUNT(*) c FROM `tabSupplier` WHERE disabled=0")
    te    = qv("SELECT COUNT(*) c FROM `tabEmployee` WHERE status='Active'")
    ne    = qv("SELECT COUNT(*) c FROM `tabEmployee` WHERE status='Active' AND date_of_joining>=%s", [ms])
    ol    = qv("SELECT COUNT(DISTINCT employee) c FROM `tabLeave Application` WHERE docstatus=1 AND from_date<=%s AND to_date>=%s", [today, today])
    pi_r  = qv("SELECT COUNT(*) c, IFNULL(SUM(paid_amount),0) t FROM `tabPayment Entry` WHERE docstatus=1 AND payment_type='Receive' AND posting_date>=%s", [ms])
    pi_p  = qv("SELECT COUNT(*) c, IFNULL(SUM(paid_amount),0) t FROM `tabPayment Entry` WHERE docstatus=1 AND payment_type='Pay' AND posting_date>=%s", [ms])
    top_c = qv("SELECT customer_name n, COUNT(*) o, IFNULL(SUM(grand_total),0) r FROM `tabSales Invoice` WHERE docstatus=1 AND posting_date>=%s GROUP BY customer_name ORDER BY r DESC LIMIT 5", [ms])
    top_i = qv("SELECT i.item_name n, SUM(i.qty) q, IFNULL(SUM(i.amount),0) a FROM `tabSales Invoice Item` i JOIN `tabSales Invoice` s ON s.name=i.parent WHERE s.docstatus=1 AND s.posting_date>=%s GROUP BY i.item_name ORDER BY a DESC LIMIT 5", [ms])

    return {
        "currency": currency, "as_of": str(today), "month_start": str(ms),
        "sales_orders":      {"this_month_count": int(_v(so_m,"c")),  "this_month_value": float(_v(so_m,"t")),  "open_count": int(_v(so_o,"c")),  "open_value": float(_v(so_o,"t")),  "overdue_count": int(_v(so_ov,"c"))},
        "quotations":        {"this_month_count": int(_v(qt_m,"c")),  "this_month_value": float(_v(qt_m,"t")),  "open_count": int(_v(qt_o,"c"))},
        "sales_invoices":    {"this_month_count": int(_v(si_m,"c")),  "this_month_value": float(_v(si_m,"t")),  "ytd_count": int(_v(si_y,"c")),   "ytd_value": float(_v(si_y,"t")),   "unpaid_count": int(_v(si_u,"c")),  "unpaid_value": float(_v(si_u,"t")),  "overdue_count": int(_v(si_ov,"c")), "overdue_value": float(_v(si_ov,"t"))},
        "purchase_orders":   {"this_month_count": int(_v(po_m,"c")),  "this_month_value": float(_v(po_m,"t")),  "open_count": int(_v(po_o,"c")),  "open_value": float(_v(po_o,"t"))},
        "purchase_invoices": {"this_month_count": int(_v(pi_m,"c")),  "this_month_value": float(_v(pi_m,"t")),  "unpaid_count": int(_v(pi_u,"c")), "unpaid_value": float(_v(pi_u,"t"))},
        "inventory":         {"stock_value": float(_v(st_v,"t")),     "low_stock_items": int(_v(ls,"c")),       "total_stock_items": int(_v(ti,"c"))},
        "customers":         {"total": int(_v(tc,"c")),               "new_this_month": int(_v(nc,"c"))},
        "suppliers":         {"total": int(_v(ts,"c"))},
        "employees":         {"active": int(_v(te,"c")),              "joined_this_month": int(_v(ne,"c")),     "on_leave_today": int(_v(ol,"c"))},
        "payments":          {"received_count": int(_v(pi_r,"c")),    "received_value": float(_v(pi_r,"t")),    "made_count": int(_v(pi_p,"c")),   "made_value": float(_v(pi_p,"t"))},
        "top_customers":     [{"name": r["n"], "orders": int(r["o"]), "revenue": float(r["r"])} for r in top_c],
        "top_items":         [{"name": r["n"], "qty": float(r["q"]),  "amount": float(r["a"])} for r in top_i],
    }


# ─────────────────────────────────────────────────────────────────
# Whitelisted endpoints
# ─────────────────────────────────────────────────────────────────
@frappe.whitelist()
def get_active_provider():
    s = frappe.get_single("Tronix AI Settings")
    p = s.ai_provider or "Groq (Free)"
    if "claude" in p.lower():
        return {"provider": "Claude", "model": s.claude_model or "claude-haiku-4-5-20251001", "badge": "🔵 Claude (Anthropic)"}
    return {"provider": "Groq", "model": s.groq_model or "llama-3.3-70b-versatile", "badge": "🟢 Groq (Free)"}


@frappe.whitelist()
def chat(message: str, history: str = "[]"):
    frappe.only_for("AI User")
    history_list = json.loads(history)
    company = frappe.defaults.get_user_default("company") or "your company"
    ui = _get_user_info()

    try:
        data = _get_full_data(ui)
        ctx = _build_context(data)
    except Exception as e:
        frappe.log_error(str(e), "Tronix AI Data Error")
        ctx = "Live data temporarily unavailable."

    system = f"""You are Tronix AI, a highly intelligent ERP business assistant for {company}.

You have FULL REAL-TIME access to the company ERPNext database. Complete data is provided below.
You can see actual names, amounts, dates, IDs — everything the current user is permitted to see.

HOW TO RESPOND:
- Answer with ACTUAL data. Use real names, real numbers, real document IDs.
- For lists: show all items with full details.
- For analysis: calculate and compare with real figures.
- For summaries: give comprehensive overview with actual numbers.
- If data is restricted by permissions: politely explain what you can't access.
- Format clearly: use bullet points for lists, show totals at the end.
- Be like a smart ERP consultant: proactive, insightful, accurate.

Today: {frappe.utils.today()} | User: {ui['user']} | Roles: {', '.join(ui['roles'])}

{'='*60}
{ctx}
{'='*60}"""

    return _ai_complete(system, history_list + [{"role": "user", "content": message}], max_tokens=2000)


@frappe.whitelist()
def get_analytics_snapshot():
    frappe.only_for("AI User")
    return _get_live_data()


@frappe.whitelist()
def analyze_data(context: str):
    frappe.only_for("AI User")
    system = (
        "You are Tronix AI, expert ERP analyst. Given real ERPNext data provide: "
        "1) 2-sentence executive summary with actual numbers. "
        "2) 3 key insights with specific figures. "
        "3) 2 recommended actions. Use real numbers only."
    )
    return _ai_complete(system, [{"role": "user", "content": f"Analyze:\n{context}"}])


SEARCHABLE_DOCTYPES = [
    "Sales Invoice", "Purchase Invoice", "Sales Order", "Purchase Order",
    "Quotation", "Customer", "Supplier", "Item", "Employee",
    "Payment Entry", "Stock Entry", "Delivery Note", "Journal Entry",
    "Leave Application", "Purchase Receipt", "Employee Task", "Task KPI Summary",
]


@frappe.whitelist()
def smart_search(query: str):
    frappe.only_for("AI User")
    system = "JSON-only bot. No markdown. No code fences. Raw JSON only."
    prompt = f'Parse: "{query}"\nDoctypes: {", ".join(SEARCHABLE_DOCTYPES)}\nReturn: {{"doctype":"...","search_term":"...","filters":{{}},"explanation":"..."}}'
    raw = _ai_complete(system, [{"role": "user", "content": prompt}], max_tokens=200)
    raw = raw.strip().replace("```json","").replace("```","").strip()
    try:
        intent = json.loads(raw)
    except Exception:
        intent = {"doctype": "Customer", "search_term": query, "filters": {}, "explanation": query}

    doctype = intent.get("doctype", "Customer")
    if doctype not in SEARCHABLE_DOCTYPES:
        doctype = "Customer"
    term = intent.get("search_term", query)
    explanation = intent.get("explanation", "")

    try:
        meta = frappe.get_meta(doctype)
        tf = meta.title_field or "name"
        results = frappe.get_list(
            doctype,
            or_filters=[["name","like",f"%{term}%"],[tf,"like",f"%{term}%"]],
            fields=["name", tf, "creation", "modified"],
            limit=10, order_by="modified desc",
        )
    except Exception as e:
        results = []
        frappe.log_error(str(e), "Tronix AI Search")

    return {"doctype": doctype, "explanation": explanation, "results": results, "total": len(results)}
