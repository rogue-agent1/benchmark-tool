#!/usr/bin/env python3
"""Benchmarking tool with statistics."""
import sys,time,math
def benchmark(fn,n=100,warmup=5):
    for _ in range(warmup): fn()
    times=[]
    for _ in range(n):
        start=time.perf_counter_ns();fn();elapsed=time.perf_counter_ns()-start
        times.append(elapsed/1e6)  # ms
    times.sort()
    mean=sum(times)/len(times)
    median=times[len(times)//2]
    std=math.sqrt(sum((t-mean)**2 for t in times)/len(times))
    p95=times[int(len(times)*0.95)]
    p99=times[int(len(times)*0.99)]
    return {"mean":mean,"median":median,"std":std,"min":times[0],"max":times[-1],"p95":p95,"p99":p99,"n":n}
def main():
    funcs=[
        ("list comprehension",lambda:[i**2 for i in range(1000)]),
        ("map+lambda",lambda:list(map(lambda i:i**2,range(1000)))),
        ("dict creation",lambda:{str(i):i for i in range(1000)}),
        ("string join",lambda:''.join(str(i) for i in range(1000))),
        ("sort 10k",lambda:sorted(list(range(10000,0,-1)))),
    ]
    print(f"{'Benchmark':<25} {'Mean':>8} {'Median':>8} {'P95':>8} {'P99':>8} {'StdDev':>8}")
    print("-"*75)
    for name,fn in funcs:
        r=benchmark(fn,n=50)
        print(f"{name:<25} {r['mean']:7.3f}ms {r['median']:7.3f}ms {r['p95']:7.3f}ms {r['p99']:7.3f}ms {r['std']:7.3f}ms")
if __name__=="__main__": main()
