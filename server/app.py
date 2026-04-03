from fastapi import FastAPI
from models import EmailAction
from environment import EmailEnv

app = FastAPI()
env = EmailEnv()

@app.post("/reset")
def reset():
    obs = env.reset()
    return {"observation": obs.dict(), "done": False}

@app.post("/step")
def step(action: EmailAction):
    obs, reward, done, _ = env.step(action)
    return {
        "observation": obs.dict(),
        "reward": reward,
        "done": done
    }

@app.get("/state")
def state():
    return env.state().dict()

@app.get("/grade")
def grade():
    return {"score": env.grade_episode()}