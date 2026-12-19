# System Calls
# Tasks:

# 1.	Write programs that use the process system calls fork(), exec(), wait(), getpid() and getppid(), and explain the parent-child relationship from the output.

# -------------------------------------------------------------------------------


import os

print("Original Process ID:", os.getpid(), flush=True)

pid = os.fork()

if pid == 0:
    # Child process
    print("Child Process", flush=True)
    print("Child PID:", os.getpid(), flush=True)
    print("Parent PID:", os.getppid(), flush=True)

    print("Executing ls command using exec()", flush=True)
    os.execlp("ls", "ls")

else:
    # Parent process
    os.wait()

    print("Parent Process")
    print("Parent PID:", os.getpid())
    print("Child PID:", pid)
    print("Child process completed")

