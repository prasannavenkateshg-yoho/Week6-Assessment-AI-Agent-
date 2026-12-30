"""
TASK 2 - Parallel Execution and Error Recovery
Run: python task2_parallel_retry.py
Python: 3.12+
"""
import asyncio
import time

failures_remaining = 0

async def get_order(order_id):
    await asyncio.sleep(1)
    return {"order_id": order_id, "amount": 2499.00}

async def get_customer(customer_id):
    await asyncio.sleep(1)
    return {"customer_id": customer_id, "name": "Customer 5"}

async def check_policy(order_id):
    await asyncio.sleep(1)
    return {"order_id": order_id, "eligible": True}

async def unreliable_lookup(order_id):
    global failures_remaining
    await asyncio.sleep(0.2)
    if failures_remaining > 0:
        failures_remaining -= 1
        raise TimeoutError("timeout")
    return {"order_id": order_id, "status": "lookup successful"}

async def retry_tool(tool, *args, max_retries=2):
    for attempt in range(max_retries + 1):
        try:
            result = await tool(*args)
            if attempt:
                print(f"Retry {attempt} succeeded")
            return result
        except Exception as exc:
            observation = {"error": str(exc), "type": type(exc).__name__}
            print(f"Tool failed: {observation['error']} -> retry {attempt + 1}")
            if attempt == max_retries:
                return observation

async def run_once(run_number):
    global failures_remaining
    failures_remaining = 1 if run_number == 1 else 0
    print(f"\n--- Run {run_number} ---")
    start = time.perf_counter()
    await get_order("1042")
    await get_customer("5")
    await check_policy("1042")
    sequential_time = time.perf_counter() - start

    start = time.perf_counter()
    parallel_results = await asyncio.gather(
        get_order("1042"),
        get_customer("5"),
        check_policy("1042"),
    )
    parallel_time = time.perf_counter() - start
    print(f"Sequential {sequential_time:.1f} s | Parallel {parallel_time:.1f} s")
    print("Parallel observations:", parallel_results)

    result = await retry_tool(unreliable_lookup, "1042", max_retries=2)
    print("Final tool observation:", result)
    print("Agent run completed without crashing.")

async def main():
    for run_number in range(1, 4):
        await run_once(run_number)

if __name__ == "__main__":
    asyncio.run(main())
