# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline (write your plan here first):
    # 1. Create a small async function that doubles a number.
    # 2. Create a coroutine for each number in the list.
    # 3. Use asyncio.gather() to run all coroutines concurrently.
    # 4. Return the results as a list.
    # TODO (Part 1, async): run one async task per number that returns n * 2, all
    #   CONCURRENTLY with asyncio.gather, and return the results as a list in the same
    #   order as `numbers`.
    async def double_number(n):
        return n * 2

    coroutines = []

    for n in numbers:
        coroutines.append(double_number(n))

    results = await asyncio.gather(*coroutines)

    return results



async def fastest(jobs):
    # Outline:
    # 1. Create a small async function that waits for a delay.
    # 2. Return the job's label after waiting.
    # 3. Create a coroutine for each job.
    # 4. Use asyncio.as_completed() to get results as they finish.
    # 5. Return the first completed job's label.
    # TODO (Part 2, async): `jobs` is a list of (label, delay) pairs. Start them all
    #   concurrently - each one just does `await asyncio.sleep(delay)` - and return the
    #   label of the FIRST job to finish. (Hint: asyncio.as_completed.)
    async def run_job(label, delay):
        await asyncio.sleep(delay)
        return label

    coroutines = []

    for label, delay in jobs:
        coroutines.append(run_job(label, delay))

    for completed in asyncio.as_completed(coroutines):
        result = await completed
        return result


def echo_once(host, port, message):
    # Outline:
    # 1. Create a TCP socket.
    # 2. Connect to the server using host and port.
    # 3. Encode the message into bytes.
    # 4. Send the message using sendall().
    # 5. Receive the server's reply.
    # 6. Close the socket.
    # 7. Decode the reply and return it as a string.
    # TODO (Part 3, sockets): open a TCP socket and connect to (host, port). Send
    #   `message` (encode it to bytes first), receive the server's reply, and return it
    #   as a string. (Hint: socket.socket, .connect, .sendall, .recv, .decode.)
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    client.connect((host, port))

    client.sendall(message.encode())

    data = client.recv(1024)

    client.close()

    return data.decode()


def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    pass


if __name__ == "__main__":
    main()
