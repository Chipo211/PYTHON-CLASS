import asyncio
import time

async def task(name): # async def means this function can run without blocking other tasks
    print(f"Starting task {name}")
    await asyncio.sleep(2) # it only pauses this tasks but allows other tasks to run at the same time
    print(f"Finished task {name}")
    return f"Result of task {name}"

async def run_asyncio():
    results = await asyncio.gather(task("A"), task("B"), task("C"))
    return list(results)#asyncio. gather - runs all tasks at the same time

if __name__ == "__main__":#this means only run this if this file is executed directly
    start_time = time.perf_counter() # starts high-precision timer
    results = asyncio.run(run_asyncio()) #runs async function properly
    elapsed_time = time.perf_counter() - start_time #calculated total time

    print("Asyncio results")
    for result in results:
        print(f" {result}") # shows results from all tasks

    print(f"\nTotal time: {elapsed_time:.2f} seconds")
    print("Note: Tasks ran concurrently using asyncio — modern approach for I/O-bound tasks")
