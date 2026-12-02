
import time
import asyncio
import threading


# Job 1: Save student record
def save_student():
    print("Saving student record...")
    time.sleep(2)
    print("Student record saved.")


# Job 2: Calculate grade
def calculate_grade():
    print("Calculating grade...")
    time.sleep(2)
    print("Grade calculated.")


# Job 3: Prepare report
def prepare_report():
    print("Preparing report...")
    time.sleep(2)
    print("Report prepared.")


# Job 4: Send notification
def send_notification():
    print("Sending notification...")
    time.sleep(2)
    print("Notification sent.")


# List of jobs
jobs = [
    save_student,
    calculate_grade,
    prepare_report,
    send_notification
]


# Sequential execution
def run_sequential():
    start = time.time()

    for job in jobs:
        job()

    end = time.time()
    return end - start


# Threading execution
def run_threading():
    start = time.time()

    threads = []

    for job in jobs:
        thread = threading.Thread(target=job)
        threads.append(thread)
        thread.start()

    # Wait for all threads to finish
    for thread in threads:
        thread.join()

    end = time.time()
    return end - start


# Asyncio jobs
async def async_save_student():
    print("Saving student record...")
    await asyncio.sleep(2)
    print("Student record saved.")


async def async_calculate_grade():
    print("Calculating grade...")
    await asyncio.sleep(2)
    print("Grade calculated.")


async def async_prepare_report():
    print("Preparing report...")
    await asyncio.sleep(2)
    print("Report prepared.")


async def async_send_notification():
    print("Sending notification...")
    await asyncio.sleep(2)
    print("Notification sent.")


# Asyncio execution
async def run_asyncio():
    start = time.time()

    await asyncio.gather(
        async_save_student(),
        async_calculate_grade(),
        async_prepare_report(),
        async_send_notification()
    )

    end = time.time()
    return end - start




def benchmark():
    sequential_times = []
    threading_times = []
    asyncio_times = []

    # Run each method 3 times
    for i in range(3):
        print(f"\nSequential Run {i + 1}")
        sequential_times.append(run_sequential())

        print(f"\nThreading Run {i + 1}")
        threading_times.append(run_threading())

        print(f"\nAsyncio Run {i + 1}")
        asyncio_times.append(asyncio.run(run_asyncio()))

    # Calculate averages
    print("\n===== PERFORMANCE RESULTS =====")

    print("Sequential Average:",
          round(sum(sequential_times) / 3, 2), "seconds")

    print("Threading Average:",
          round(sum(threading_times) / 3, 2), "seconds")

    print("Asyncio Average:",
          round(sum(asyncio_times) / 3, 2), "seconds")


if __name__ == "__main__":
    benchmark()


if __name__ == "__main__":
    print("\n--- Sequential Execution ---")
    sequential_time = run_sequential()
    print("Sequential Time:", round(sequential_time, 2), "seconds")

    print("\n--- Threading Execution ---")
    threading_time = run_threading()
    print("Threading Time:", round(threading_time, 2), "seconds")

    print("\n--- Asyncio Execution ---")
    asyncio_time = asyncio.run(run_asyncio())
    print("Asyncio Time:", round(asyncio_time, 2), "seconds")
