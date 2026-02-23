import os
import subprocess
from fastapi import FastAPI, HTTPException
from fastapi.responses import PlainTextResponse

app = FastAPI()

def need(k: str) -> str:
    v = os.environ.get(k)
    if not v:
        raise RuntimeError(f"Missing env var: {k}")
    return v

@app.get("/run", response_class=PlainTextResponse)
def run(token: str):
    expected = need("TRIGGER_TOKEN")
    if token != expected:
        raise HTTPException(status_code=403, detail="Forbidden")

    p = subprocess.run(
        ["python", "-u", "openclaw_job.py"],
        capture_output=True,
        text=True,
        timeout=180
    )

    out = (p.stdout or "")[-6000:]
    err = (p.stderr or "")[-6000:]

    if p.returncode != 0:
        return f"[FAIL]\n{out}\n\n[stderr]\n{err}"
    return f"[OK]\n{out}"
