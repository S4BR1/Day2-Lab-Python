from fastapi import FastAPI, HTTPException
from models import Server, ServerIn, ServerOut
from health import HealthChecker

app = FastAPI()

_store: dict[int, Server] = {}
_counter = 0
checker = HealthChecker()


@app.get("/health")
async def health():
    return {"status": "ok", "servers": len(_store)}


@app.post("/servers", response_model=ServerOut)
async def create_server(server: ServerIn):
    global _counter
    _counter += 1

    new_server = Server(
        id=_counter,
        name=server.name,
        host=server.host,
        port=server.port,
        tags=server.tags,
    )

    _store[_counter] = new_server
    return new_server


@app.get("/servers", response_model=list[ServerOut])
async def get_servers(status: str | None = None):
    servers = list(_store.values())
    if status:
        servers = [s for s in servers if s.status == status]
    return servers


@app.get("/servers/{server_id}", response_model=ServerOut)
async def get_server(server_id: int):
    if server_id not in _store:
        raise HTTPException(404, "Not found")
    return _store[server_id]


@app.delete("/servers/{server_id}")
async def delete_server(server_id: int):
    if server_id not in _store:
        raise HTTPException(404, "Not found")
    del _store[server_id]


@app.post("/servers/{server_id}/check", response_model=ServerOut)
async def check_server(server_id: int):
    if server_id not in _store:
        raise HTTPException(404, "Not found")

    server = await checker.check(_store[server_id])
    return server