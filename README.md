# Offline-First Emergency Medical Access Logging System

## Overview
This project implements an offline-first blockchain-based system to log emergency medical data access securely when internet connectivity is unavailable and synchronize the logs to blockchain once connectivity is restored.

## Problem Statement
Traditional blockchain systems require continuous internet connectivity, which is not always available during medical emergencies in remote or disaster-affected areas.

## Proposed Solution
The system logs emergency access events locally using hash-linked records and synchronizes verified logs to a blockchain when connectivity is restored, ensuring integrity and accountability.

## Key Features
- Offline emergency access logging
- Hash-based tamper detection
- Blockchain synchronization after connectivity restoration
- Secure and immutable audit trail

## Technologies Used
- Python
- SHA-256 Hashing
- JSON for local storage
- Blockchain simulation

## How to Run
```bash
python emergency_log.py
