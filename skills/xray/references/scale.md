# Scale and reliability

The question is: **what breaks first as this grows, at roughly what size, and what happens then?**

## 1. Choose the axes and the numbers

Pick the ones that fit: users, requests, tenants, connections, sessions, data size, history length, file size, devices, team size, cost. For each, write today's value, the expected value and ten times today's. If nobody knows, state an assumption. Don't design for a size the product has no reason to expect.

## 2. Find the limits

Follow each important flow and work out how the cost grows: per request, per connected client, per stored item. Multiply it out, for example "a 2 MB snapshot × 5 clients × 10 changes a second = 100 MB/s". An estimate with visible inputs is useful, but label it *To measure*.

| Area | Questions |
|---|---|
| Data access | Queries inside loops, missing indexes, no paging, reading everything to use a little? |
| Data growth | What grows forever: tables, logs, files, caches, maps in memory? Who cleans it up? |
| Blocking work | Heavy or synchronous work on an event loop, UI thread or request path? |
| State | What stops a second instance running: memory, local disk, locks, timers? |
| Fan-out | Is everything sent to everyone on every change? Could it send only differences? |
| Queues | Is there a limit? What happens when it is full? Are jobs safe to run twice? |
| Contention | One lock, one row, one worker or one key that everything needs? |
| Caches | How are they invalidated? Can the system survive starting with an empty one? |
| Clients | Bundle size, start-up, long lists, rendering, battery and poor networks? |
| Outside services | Quotas, rate limits and cost at ten times the use? |

## 3. Find out how it fails

| Area | Questions |
|---|---|
| Timeouts | Does every outgoing call have a sensible one? Does work stop once nobody is waiting? |
| Retries | Limited, with growing random delays? Only for temporary errors? Do retries in several layers multiply? |
| Overload | Does it refuse early, or accept everything until it falls over? |
| Reduced service | What still works when a dependency is down? Is that path ever tested? |
| Restarts | Do all clients reconnect at once? Could a health check restart a busy process into a loop? |
| Partial failure | What if it stops between two writes? Are writes atomic and migrations reversible? |
| Recovery | Are there backups, and has a restore been tried? Does it recover without a person? |
| Visibility | Would anyone know? Are there useful logs, metrics for slow cases and not only averages, and alerts? |
| Release | Can a bad version be stopped or rolled back? Do old clients still work with the new server? |

## 4. Report

For each issue give the axis, the estimated limit, how it fails and the **cheapest next step**. Often that is a measurement: name the scenario, the tool and the number that would justify the work.

Suggest the simplest fix that covers the expected size: an index, a limit, paging or sending differences before a new service, queue or database. Splitting into microservices is mostly a way to let teams work separately, so recommend it for speed only with evidence.

Offer to run a load test or profile. Never run one against a shared or live system without clear approval.

Sources: [Addressing cascading failures, Google SRE book](https://sre.google/sre-book/addressing-cascading-failures/), [Launch coordination checklist, Google SRE book](https://sre.google/sre-book/launch-checklist/)
