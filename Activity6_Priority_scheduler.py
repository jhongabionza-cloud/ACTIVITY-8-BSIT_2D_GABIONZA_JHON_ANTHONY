import heapq

def run_scheduler(jobs):
    priority_queue = []

    # Each job is (priority, job name).
    for priority, job_name in jobs:
        heapq.heappush(priority_queue, (-priority, job_name))

    release_order = []

    print("Released jobs:")

    while len(priority_queue) > 0:
        priority, job_name = heapq.heappop(priority_queue)

        # Priority was made negative so the largest priority comes first.
        priority = -priority

        print(job_name, "Priority:", priority)
        release_order.append(job_name)

    return release_order


jobs = [
    (2, "Job A"),
    (5, "Job B"),
    (1, "Job C"),
    (4, "Job D")
]

order = run_scheduler(jobs)
print("Release order:", order)
