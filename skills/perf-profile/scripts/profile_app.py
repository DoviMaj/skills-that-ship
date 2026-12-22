#!/usr/bin/env python3
"""CPU and memory of one running app, per process, on macOS. Read-only: it only watches.

  profile_app.py --match "My App.app"            every process whose program path contains the text
  profile_app.py --pid 1234 --children           one process and everything it started
  profile_app.py                                 the busiest processes on the machine

CPU is the average over the whole run, in % of ONE core. Command arguments are never printed: they can hold secrets.
"""
import argparse
import collections
import os
import platform
import re
import subprocess
import sys
import time

ROLES = (("--type=renderer", "window (renderer)"), ("--type=gpu-process", "graphics (GPU process)"),
         ("--type=utility", "helper (utility)"))
UNITS = {"B": 1 / 1048576, "KB": 1 / 1024, "MB": 1, "GB": 1024}


def output_of(*command):
    return subprocess.run(command, capture_output=True, text=True, check=False).stdout


def seconds_of(clock):
    """ps prints [days-]hours:minutes:seconds.hundredths."""
    days, _, rest = clock.rpartition("-")
    total = 0.0
    for part in rest.split(":"):
        total = total * 60 + float(part)
    return total + int(days or 0) * 86400


def snapshot():
    """pid -> (parent pid, CPU seconds, resident MB, program path)"""
    processes = {}
    for line in output_of("ps", "-Ao", "pid=,ppid=,time=,rss=,comm=").splitlines():
        fields = line.split(None, 4)
        if len(fields) == 5:
            pid, parent, clock, resident, program = fields
            processes[int(pid)] = (int(parent), seconds_of(clock), int(resident) / 1024, program)
    return processes


def chosen(processes, options):
    pids = set(options.pid)
    if options.match:
        pids |= {pid for pid, process in processes.items() if options.match.lower() in process[3].lower()}
    if options.children:
        grew = True
        while grew:
            more = {pid for pid, process in processes.items() if process[0] in pids} - pids
            pids |= more
            grew = bool(more)
    return pids - {os.getpid()}


def footprint_mb(pid):
    """What Activity Monitor calls Memory: it counts compressed and swapped pages, which resident size leaves out."""
    found = re.search(r"Footprint: ([\d.]+) (\w+)", output_of("footprint", "-p", str(pid)))
    return float(found[1]) * UNITS.get(found[2], 0) if found else None


def role_of(pid):
    arguments = output_of("ps", "-o", "args=", "-p", str(pid))
    return next((role for flag, role in ROLES if flag in arguments), "")


def newest_pid():
    """macOS hands out process ids in order, so two of these tell how many processes started in between."""
    child = subprocess.Popen(["/usr/bin/true"])
    child.wait()
    return child.pid


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--match", help="text in the program's path, e.g. 'Slack.app'")
    parser.add_argument("--pid", type=int, action="append", default=[], help="a process id (repeatable)")
    parser.add_argument("--children", action="store_true", help="also everything those processes started")
    parser.add_argument("--seconds", type=int, default=30)
    parser.add_argument("--top", type=int, default=15, help="rows to print")
    options = parser.parse_args()
    if platform.system() != "Darwin":
        sys.exit("This script reads macOS tools (ps, footprint). On Linux use pidstat, on Windows Performance Monitor.")
    if options.seconds < 1:
        sys.exit("--seconds must be 1 or more.")

    is_whole_machine = not (options.match or options.pid)
    first, started, first_pid = snapshot(), time.time(), newest_pid()
    if not is_whole_machine and not chosen(first, options) & first.keys():
        sys.exit("No running process matches.")
    known, launched, latest = set(first), collections.Counter(), first
    while time.time() - started < options.seconds:
        time.sleep(1)
        latest = snapshot()
        for pid in latest.keys() - known:
            launched[os.path.basename(latest[pid][3])] += 1
        known |= latest.keys()
    elapsed, launches = time.time() - started, newest_pid() - first_pid

    pids = set(latest) if is_whole_machine else chosen(latest, options)
    rows = [((latest[pid][1] - (first[pid][1] if pid in first else 0)) / elapsed * 100, pid) for pid in pids & latest.keys()]
    rows.sort(reverse=True)

    print(f"{platform.machine()}, {os.cpu_count()} cores, load {os.getloadavg()[0]:.1f}, {elapsed:.0f} s")
    print(output_of("sysctl", "-n", "vm.swapusage").strip())
    if launches >= 0:  # process ids start over after 99,999
        print(f"New processes, whole machine: about {launches / elapsed:.0f} a second")
        names = ", ".join(f"{name} {count}" for name, count in launched.most_common(5))
        if names:
            print(f"  caught starting (short ones are missed): {names}")
    print(f"\n{'CPU %':>6} {'Memory':>9} {'Resident':>9} {'pid':>7}  process")
    total_cpu = total_memory = 0.0
    unread = 0
    for index, (cpu, pid) in enumerate(rows):
        total_cpu += cpu
        if is_whole_machine and index >= options.top:
            continue
        memory = footprint_mb(pid)
        unread += memory is None
        total_memory += memory or 0
        if index < options.top:
            shown = f"{memory:.0f} MB" if memory is not None else "?"
            role = role_of(pid)
            name = os.path.basename(latest[pid][3]) + (f"  [{role}]" if role else "")
            print(f"{cpu:6.1f} {shown:>9} {latest[pid][2]:6.0f} MB {pid:>7}  {name}")
    print(f"\nTotal: {total_cpu:.1f}% of one core = {total_cpu / os.cpu_count():.1f}% of this machine, {len(rows)} processes")
    if not is_whole_machine:
        note = f" ({unread} processes could not be read)" if unread else ""
        print(f"Memory: {total_memory:.0f} MB{note}")


if __name__ == "__main__":
    main()
