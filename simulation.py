import threading
import time
import random
from lru_cache import LRUCache

# Initialize LRU Cache with capacity 100
CACHE_CAPACITY = 100
cache = LRUCache(CACHE_CAPACITY)

# Statistics to print at the end
hits = 0
misses = 0
evictions = 0
ops_count = 0
stats_lock = threading.Lock()


def worker(thread_id, num_ops):
    global hits, misses, ops_count

    local_hits = 0
    local_misses = 0

    for _ in range(num_ops):
        # 60% read, 40% write
        is_read = random.random() < 0.6
        key = random.randint(
            1, 200
        )  # Key range is larger than capacity to force evictions

        if is_read:
            val = cache.get(key)
            if val != -1:
                local_hits += 1
            else:
                local_misses += 1
        else:
            value = f"value_from_thread_{thread_id}_{key}"
            cache.put(key, value)

        # Tiny sleep to increase chance of context switching
        if random.random() < 0.01:
            time.sleep(0.001)

    with stats_lock:
        hits += local_hits
        misses += local_misses
        ops_count += num_ops


def run_simulation():
    print(f"Starting simulation with cache capacity: {CACHE_CAPACITY}")
    num_threads = 5
    ops_per_thread = 20000
    threads = []

    start_time = time.time()

    for i in range(num_threads):
        t = threading.Thread(target=worker, args=(i, ops_per_thread))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    end_time = time.time()

    print("\n--- Simulation Results ---")
    print(f"Total Operations: {ops_count}")
    print(f"Total Threads: {num_threads}")
    print(f"Final Cache Size: {cache.size()} (Expected: <= {CACHE_CAPACITY})")
    print(f"Hits: {hits}")
    print(f"Misses: {misses}")
    print(f"Time Taken: {end_time - start_time:.2f} seconds")

    # Verify doubly linked list integrity
    with cache.lock:
        print("\nVerifying doubly linked list integrity...")
        count_forward = 0
        curr = cache.head.next
        while curr != cache.tail:
            count_forward += 1
            curr = curr.next

        count_backward = 0
        curr = cache.tail.prev
        while curr != cache.head:
            count_backward += 1
            curr = curr.prev

        print(f"Forward node count: {count_forward}")
        print(f"Backward node count: {count_backward}")
        print(f"Dictionary size: {len(cache.cache)}")

        if count_forward == count_backward == len(cache.cache):
            print("SUCCESS: Data structures are consistent!")
        else:
            print("ERROR: Data structure inconsistency detected!")


if __name__ == "__main__":
    run_simulation()
