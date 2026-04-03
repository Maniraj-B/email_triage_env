---
title: Email Triage Environment
emoji: 📧
colorFrom: blue
colorTo: indigo
sdk: docker
app_file: Dockerfile
pinned: false
---

# Email Triage & Inbox Management Environment (OpenEnv)

## Overview

This project implements a real-world AI training and evaluation environment for email triage and inbox management using the OpenEnv specification.

The environment simulates how human agents process incoming emails by performing classification, prioritization, and response generation. It is designed to evaluate decision-making capabilities of AI agents in a realistic workflow setting.

---

## Motivation

Organizations handle large volumes of emails daily, including:

* Refund requests
* Delivery issues
* Customer complaints
* General inquiries

Efficient handling requires more than classification — it involves sequential decision-making, prioritization, and appropriate communication.

This environment models that process and provides a structured benchmark for training and evaluating intelligent agents.

---

## Environment Design

### Core Concept

The agent interacts with a dynamic inbox containing multiple emails. For each email, the agent must:

1. Classify the priority (urgent or normal)
2. Generate an appropriate response
3. Progress through the inbox

This creates a multi-step decision-making environment rather than a single-step task.

---

## Observation Space

Each step returns:

* `email_text`: content of the current email
* `step`: current step number
* `history`: list of previous actions

---

## Action Space

The agent interacts with the environment using:

```json
{
  "action_type": "classify | respond",
  "content": "string"
}
```

---

## Tasks

The environment includes three levels of difficulty:

### Easy

* Simple refund requests with clear intent

### Medium

* Order-related queries with moderate ambiguity

### Hard

* Complex complaints such as double charges or delayed support
* Requires correct prioritization and response

---

## Reward Design

The reward function provides continuous feedback:

* Correct classification yields high reward
* Relevant and appropriate responses yield high reward
* Incorrect decisions yield partial reward
* Inefficient or unnecessary steps reduce effectiveness

This ensures learning signals are available throughout the episode rather than only at completion.

---

## Grading System

A deterministic grading function evaluates:

* Classification accuracy
* Response quality

The final score ranges between 0.0 and 1.0, ensuring reproducibility and consistency across runs.

---

## Baseline Agent

A rule-based agent is provided in `inference.py`:

* Uses simple keyword-based heuristics
* Demonstrates interaction with the environment
* Produces reproducible scores

---

## Deployment

The environment is deployed as a Docker-based Hugging Face Space.

### Live API

https://manirajb-email-triage-env.hf.space

### Available Endpoints

* `POST /reset` — Initialize environment
* `POST /step` — Execute action
* `GET /state` — Retrieve current state
* `GET /grade` — Get final evaluation score

---

## Setup Instructions

### Clone Repository

```bash
git clone https://github.com/Maniraj-B/email_triage_env.git
cd email_triage_env
```

### Run Locally

```bash
cd server
python -m uvicorn app:app --reload
```

### Run Inference

```bash
cd ..
python inference.py
```

---

## Docker

```bash
docker build -t email-env .
docker run -p 7860:7860 email-env
```

---

## Example Output

```
[START] task=email_triage env=local_env model=rule_based
[STEP] step=1 action=classify reward=1.00 done=false error=null
[STEP] step=2 action=respond reward=1.00 done=true error=null
[END] success=true steps=2 score=1.000 rewards=1.00,1.00
```

---

## Key Features

* Real-world task simulation (email triage)
* Multi-step decision-making environment
* Structured reward shaping
* Deterministic grading system
* Fully deployable via Docker and Hugging Face
* OpenEnv-compatible design

---

## Future Work

* Multi-agent collaboration
* Email thread handling
* Advanced NLP-based grading
* Integration with real-world datasets

---

## Authors

Maniraj B
Scaler x Meta PyTorch Hackathon Submission

---

## License

MIT License
