from fastapi import FastAPI
from fastapi.responses import JSONResponse
from server.models import EmailAction
from server.environment import EmailEnv
import uvicorn

app = FastAPI()
env = EmailEnv()


@app.post("/reset")
def reset():
    obs = env.reset()

    return JSONResponse(content={
        "observation": {
            "email_text": obs.email_text,
            "step": obs.step,
            "history": obs.history
        },
        "reward": 0.0,
        "done": False,
        "info": {}
    })


@app.post("/step")
def step(action: EmailAction):
    obs, reward, done, info = env.step(action)

    return JSONResponse(content={
        "observation": {
            "email_text": obs.email_text,
            "step": obs.step,
            "history": obs.history
        },
        "reward": float(reward),
        "done": bool(done),
        "info": info if info else {}
    })


@app.get("/state")
def state():
    s = env.state()
    return JSONResponse(content={
        "step_count": s.step_count,
        "done": s.done
    })


@app.get("/grade")
def grade():
    return JSONResponse(content={
        "score": float(env.grade_episode())
    })



def main():
    uvicorn.run("server.app:app", host="0.0.0.0", port=7860)



if __name__ == "__main__":
    main()