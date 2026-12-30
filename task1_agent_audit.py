"""
TASK 1 - Agent Core and Audit Trail
Run: python task1_agent_audit.py
Python: 3.12+
"""
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

ORDERS = {
    "1042": {"order_id": "1042", "customer_id": "5", "amount": 2499.00, "status": "delivered"},
}
CUSTOMERS = {
    "5": {"customer_id": "5", "name": "Customer 5", "email": "customer5@example.com"},
}
POLICIES = {"1042": {"eligible": True, "reason": "Within the refund policy period"}}

def mask_email(value):
    if "@" not in value:
        return value
    name, domain = value.split("@", 1)
    return (name[:1] + "***@" + domain) if name else "***@" + domain

def get_order(order_id):
    return ORDERS.get(str(order_id), {"error": "Order not found"})

def get_customer(customer_id):
    customer = CUSTOMERS.get(str(customer_id))
    if not customer:
        return {"error": "Customer not found"}
    return {**customer, "email": mask_email(customer["email"])}

def check_policy(order_id):
    return POLICIES.get(str(order_id), {"eligible": False, "reason": "No policy record"})

def draft_email(customer_id, text):
    customer = CUSTOMERS.get(str(customer_id))
    if not customer:
        return {"error": "Customer not found"}
    return {"status": "DRAFTED", "to": mask_email(customer["email"]), "body": text}

def issue_refund(order_id, amount):
    # Risky action: never execute automatically.
    return {"status": "PENDING APPROVAL", "order_id": str(order_id), "amount": float(amount)}

TOOL_REGISTRY = {
    "get_order": {"function": get_order, "schema": {"order_id": "string"}, "risk": "READ"},
    "get_customer": {"function": get_customer, "schema": {"customer_id": "string"}, "risk": "READ"},
    "check_policy": {"function": check_policy, "schema": {"order_id": "string"}, "risk": "READ"},
    "draft_email": {"function": draft_email, "schema": {"customer_id": "string", "text": "string"}, "risk": "WRITE"},
    "issue_refund": {"function": issue_refund, "schema": {"order_id": "string", "amount": "number"}, "risk": "DELETE/SEND"},
}

def write_audit(record, path="task1_audit.jsonl"):
    with Path(path).open("a", encoding="utf-8") as file:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")

def call_tool(name, arguments):
    tool = TOOL_REGISTRY[name]
    return tool["function"](**arguments)

def run_agent():
    run_id = str(uuid.uuid4())
    order_id = "1042"
    steps = [
        ("get_order", {"order_id": order_id}, "Retrieve order details"),
        ("check_policy", {"order_id": order_id}, "Check refund eligibility"),
    ]
    print("Customer 5 asks for a refund for order 1042")
    order = None
    policy = None

    for step_number, (action, action_input, decision) in enumerate(steps, start=1):
        observation = call_tool(action, action_input)
        if action == "get_order":
            order = observation
        else:
            policy = observation
        record = {
            "run_id": run_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "step": step_number,
            "thought": decision,  # Short decision summary, not private reasoning.
            "action": action,
            "action_input": action_input,
            "observation": observation,
            "tokens": 0,
        }
        write_audit(record)
        print(f"Step {step_number}: {action}({', '.join(f'{k}={v}' for k, v in action_input.items())}) -> {observation}")

    if order and "error" not in order and policy and policy.get("eligible"):
        amount = order["amount"]
        action_input = {"order_id": order_id, "amount": amount}
        observation = call_tool("issue_refund", action_input)
        record = {
            "run_id": run_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "step": 3,
            "thought": "Policy permits a refund; request human approval before execution",
            "action": "issue_refund",
            "action_input": action_input,
            "observation": observation,
            "tokens": 0,
        }
        write_audit(record)
        print(f"Step 3: issue_refund -> {observation['status']}")
    else:
        print("Refund not eligible; no refund action created.")

    print("\nFULL AUDIT TRAIL")
    for line in Path("task1_audit.jsonl").read_text(encoding="utf-8").splitlines():
        record = json.loads(line)
        if record["run_id"] == run_id:
            print(json.dumps(record, indent=2))

if __name__ == "__main__":
    # Start a fresh audit file for a clean demonstration.
    Path("task1_audit.jsonl").write_text("", encoding="utf-8")
    run_agent()

