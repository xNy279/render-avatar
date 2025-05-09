from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import requests

app = FastAPI()

ROBLOSECURITY = "your_cookie_here"

@app.post("/render-avatar")
async def render_avatar(request: Request):
    try:
        body = await request.json()

        headers = {
            "Content-Type": "application/json",
            "Cookie": f".ROBLOSECURITY={ROBLOSECURITY}"
        }

        roblox_response = requests.post(
            "https://avatar.roblox.com/v1/avatar/render",
            json=body,
            headers=headers
        )

        return JSONResponse(content=roblox_response.json(), status_code=roblox_response.status_code)

    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)
