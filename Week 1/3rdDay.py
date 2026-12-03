## 3 day

import asyncio
import time


def say_hallo(name: str) -> str:
    return f"Hello, {name}!"

async def  say_hallo_async(name):
    print(f"Preparing to greet {name}...")
    await asyncio.sleep(1)  # Simulate an asynchronous operation
    print(f"Hello, {name}!")

print(say_hallo("Alice"))  # Output: Hello, Alice!
asyncio.run(say_hallo_async("Bob")) 
print(say_hallo("Alice"))  # Output: Hello, Alice!


async def task(name):
    print(f"Task for {name} started.")
    await asyncio.sleep(2)  # Simulate a longer asynchronous operation
    print(f"Task for {name} completed.")

# async def main():
#     tasks = [task("Task 1"), task("Task 2"), task("Task 3")]
#     await asyncio.gather(*tasks)

# asyncio.run(main())



async def fecth_data(no: int) -> dict:
    await asyncio.sleep(1)  # Simulate a network request or data fetching   
    return {
        "name": f"Part_no_{no}",
        "part_id": no,
        "status": "Fetched"
    }

async def sequnitial_data_fetching():
    resutl = []
    for i in range(1, 11):
        data = await fecth_data(i)
        resutl.append(data)
    return resutl


async def concurrent_data_fetching():
    tasks = [fecth_data(i) for i in range(1, 11)]
    results = await asyncio.gather(*tasks)
    return results


async def main():
    start1 = time.perf_counter()
    print(f"timing {start1} ")
    print("Starting sequential data fetching...")
    sequential_results = await sequnitial_data_fetching()
    print("Sequential results:", sequential_results)
    end1 = time.perf_counter()
    print(f"timing {end1} ")
    print(f"Sequential fetching took {end1 - start1:.2f} seconds.")

    start2 = time.perf_counter()
    print(f"timing {start2} ")
    print("\nStarting concurrent data fetching...")
    concurrent_results = await concurrent_data_fetching()
    print("Concurrent results:", concurrent_results)
    end2 = time.perf_counter()
    print(f"timing {end2} ")
    print(f"Concurrent fetching took {end2 - start2:.2f} seconds.")


asyncio.run(main())