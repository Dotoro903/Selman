#!/usr/bin/env python3

import asyncio
import sys

import termios
import tty

exit_flag = False


async def event_listener():
    global exit_flag
    while not exit_flag:
        b = await asyncio.get_event_loop().run_in_executor(
            None, sys.stdin.buffer.read, 1
        )
        if b == b"q":
            exit_flag = True
            return None

async def tick2():
    while True:
        await asyncio.sleep(0.2)

        sys.stdout.write(" 2 ")
        sys.stdout.flush()

async def tick():
    global exit_flag
    while not exit_flag:
        await asyncio.sleep(0.2)

        sys.stdout.write(" 1 ")
        sys.stdout.flush()


async def main():

    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)

    try:
        tty.setraw(fd)
        tty.setcbreak(fd)

        print("Start of main coroutine")

        tasks = []
        async with asyncio.TaskGroup() as tg:
            tasks.append(tg.create_task(tick()))
            tasks.append(tg.create_task(event_listener()))

        results = [task.result() for task in tasks]

    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)
        print("end of main coroutine")


if __name__ == "__main__":
    asyncio.run(main())
