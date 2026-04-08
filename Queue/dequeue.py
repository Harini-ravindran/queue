queue=[10,20,30]
if len(queue)==0:
    print("queue is empty")
else:
    removed=queue.pop(0)
    print("Dequed value:",removed)
print("Queue after dequeue:",queue)