import requests
import time

BASE_URL = "http://127.0.0.1:8000"

MAX_STEPS = 5


def log_start():
    print("[START] task=email_triage env=local_env model=rule_based", flush=True)


def log_step(step, action, reward, done):
    print(
        f"[STEP] step={step} action={action} reward={reward:.2f} done={str(done).lower()} error=null",
        flush=True,
    )


def log_end(success, steps, score, rewards):
    rewards_str = ",".join(f"{r:.2f}" for r in rewards)
    print(
        f"[END] success={str(success).lower()} steps={steps} score={score:.3f} rewards={rewards_str}",
        flush=True,
    )


def decide_action(observation, step):
    email = observation["email_text"].lower()

    # Step 1 → classify
    if step == 1:
        if "refund" in email or "charged" in email:
            return {"action_type": "classify", "content": "urgent"}
        else:
            return {"action_type": "classify", "content": "normal"}

    # Step 2 → respond
    else:
        return {
            "action_type": "respond",
            "content": "Sorry for the issue, we will resolve it immediately"
        }


def main():
    log_start()

    # Reset env
    res = requests.post(f"{BASE_URL}/reset")
    data = res.json()

    observation = data["observation"]
    done = data["done"]

    rewards = []
    steps_taken = 0

    for step in range(1, MAX_STEPS + 1):
        if done:
            break

        action = decide_action(observation, step)

        res = requests.post(f"{BASE_URL}/step", json=action)
        result = res.json()

        reward = result.get("reward", 0.0)
        done = result.get("done", False)
        observation = result.get("observation", {})

        rewards.append(reward)
        steps_taken = step

        log_step(step, action["action_type"], reward, done)

        time.sleep(0.2)

        if done:
            break

    # Get final score
    res = requests.get(f"{BASE_URL}/grade")
    score = res.json().get("score", 0.0)

    success = score >= 0.7

    log_end(success, steps_taken, score, rewards)


if __name__ == "__main__":
    main()