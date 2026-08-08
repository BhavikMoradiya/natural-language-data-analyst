# Evaluation and Benchmark Plan

This project does not publish fake benchmark numbers.

## Current State

Implemented: Analytics API skeleton, SQL safety docs, tests, ADRs, CI.

## Metrics to Capture

- Functional correctness
- Latency p50/p95/p99
- Error rate
- Token usage where model calls exist
- Estimated cost per request where provider pricing is configured
- Domain-specific quality metrics for this project
- Security/adversarial pass rate where applicable

## Benchmark Rules

1. Record hardware, model/provider version, dataset version, configuration, and date.
2. Keep raw benchmark artifacts under `examples/evaluation-runs/` or another clearly named output directory.
3. Do not compare systems unless inputs and evaluation criteria are identical.
4. Label synthetic data as synthetic.
5. Label simulated workflows as simulated.

## First Reproducible Benchmark Target

The first benchmark should validate the working vertical slice after implementation, not this scaffold.
