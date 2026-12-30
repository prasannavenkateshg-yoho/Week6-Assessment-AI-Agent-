"""
TASK 4 - Router and Multi-Agent Design
Run: python task4_router_agents.py
Python: 3.12+
"""
import asyncio

def refund_agent(request):
    return f"Refund specialist: I will check refund eligibility for: {request}"

def order_status_agent(request):
    return f"Order-status specialist: I will look up the order status for: {request}"

def general_info_agent(request):
    return f"General-info specialist: I can help with: {request}"

def route_request(request):
    text = request.lower()
    refund_words = ("refund", "money back", "return", "reimburse")
    status_words = ("where is", "track", "tracking", "delivery", "order status", "shipped")
    if any(word in text for word in refund_words):
        return "refund"
    if any(word in text for word in status_words):
        return "order-status"
    return "general-info"

AGENTS = {
    "refund": refund_agent,
    "order-status": order_status_agent,
    "general-info": general_info_agent,
}

TESTS = [
    ("I want a refund for my damaged item", "refund"),
    ("Please return my payment", "refund"),
    ("How can I get my money back?", "refund"),
    ("Where is my order?", "order-status"),
    ("Track my package please", "order-status"),
    ("Has my order shipped?", "order-status"),
    ("What are your store hours?", "general-info"),
    ("How can I contact support?", "general-info"),
    ("Do you offer gift wrapping?", "general-info"),
]

async def inventory_subtask():
    await asyncio.sleep(0.3)
    return "Inventory check: item availability confirmed."

async def delivery_subtask():
    await asyncio.sleep(0.3)
    return "Delivery check: standard delivery estimate is 3-5 days."

async def run_parallel_subtasks():
    inventory, delivery = await asyncio.gather(inventory_subtask(), delivery_subtask())
    return "Combined answer: " + inventory + " " + delivery

def print_architecture():
    print("\n6-line orchestrator and sub-agent design:")
    lines = [
        "1. The router receives the customer request and identifies its intent.",
        "2. The orchestrator validates the request and selects the required workflow.",
        "3. The refund sub-agent checks order details and refund policy.",
        "4. The order-status sub-agent retrieves tracking and delivery information.",
        "5. The general-info sub-agent answers store and product questions.",
        "6. Parallel sub-agents are worthwhile when independent tasks can run together to reduce latency.",
    ]
    print("\n".join(lines))

def main():
    correct = 0
    print("ROUTING TESTS")
    for request, expected in TESTS:
        selected = route_request(request)
        passed = selected == expected
        correct += int(passed)
        print(f"Request: {request}\nExpected: {expected} | Routed: {selected} | {'PASS' if passed else 'FAIL'}\n")
    print(f"Routing accuracy {correct}/{len(TESTS)}")
    print("\nSPECIALIST AGENT EXAMPLE")
    sample = "I want a refund for order 1042"
    selected = route_request(sample)
    print(AGENTS[selected](sample))
    print_architecture()
    print("\nPARALLEL SUB-TASKS")
    print(asyncio.run(run_parallel_subtasks()))

if __name__ == "__main__":
    main()
