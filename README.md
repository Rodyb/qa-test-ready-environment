## Episode 4 – Preparing a Test-Ready Environment

This repository is part of the Q-volution series and focuses on **making a test environment test-ready**.

In many teams, QA inherits shared environments with leftover state, manual fixes, and unclear configuration. Tests may run, but failures are hard to trust because the environment itself isn’t predictable. Episode 4 addresses that problem.

### What this repo shows

* How to prepare an environment so it is **ready for testing**
* How to install required tools and dependencies consistently
* How to ensure a known, clean starting state before tests run

This episode intentionally stops **before** defining how the application runs. That responsibility comes later.

### Repository structure

* **/terraform**
  Creates the infrastructure for a disposable test environment.

* **/ansible**
  Prepares the environment so it is test-ready: tools installed, configuration applied, and state verified.

Terraform builds the environment.
Ansible prepares it.

### Why this matters for QA

Without a prepared environment, test results are unreliable.
This episode shows how separating **infrastructure** from **preparation** gives QA a stable foundation before execution and testing are defined in later episodes.
