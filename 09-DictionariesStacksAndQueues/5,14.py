import queue

q = queue.Queue()
ticket = 0

while True:
    action = input("Enter '+' (new customer) or '-' (serve): ")

    if action == "+":
        ticket += 1
        q.put(ticket)
        print("Added ticket:", ticket)

    elif action == "-":
        if not q.empty():
            print("Serving ticket:", q.get())
        else:
            print("No customers in queue")