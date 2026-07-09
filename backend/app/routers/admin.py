import json
import os
import secrets

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials

from app.config import ADMIN_PASSWORD, ADMIN_USERNAME, AGENT_CONFIG_PATH
from app.models.admin import AgentConfig, KBItem
from app.services.kb_service import KBService

router = APIRouter(tags=["admin"])
security = HTTPBasic()


def verify_credentials(credentials: HTTPBasicCredentials = Depends(security)):
    is_user = secrets.compare_digest(
        credentials.username.encode("utf8"), ADMIN_USERNAME.encode("utf8")
    )
    is_pass = secrets.compare_digest(
        credentials.password.encode("utf8"), ADMIN_PASSWORD.encode("utf8")
    )
    if not (is_user and is_pass):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Basic"},
        )
    return True


kb_service = KBService()


def _read_config() -> dict:
    if not os.path.exists(AGENT_CONFIG_PATH):
        raise HTTPException(status_code=404, detail="Config file not found")
    try:
        with open(AGENT_CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="Config file is corrupted")


def _write_config(data: dict) -> None:
    try:
        with open(AGENT_CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except IOError:
        raise HTTPException(status_code=500, detail="Failed to write config file")


@router.get("/config")
async def get_config(_: bool = Depends(verify_credentials)):
    data = _read_config()
    return AgentConfig(**data)


@router.put("/config")
async def update_config(config: AgentConfig, _: bool = Depends(verify_credentials)):
    _write_config(config.model_dump())
    return {"status": "ok"}


@router.get("/kb")
async def list_kb(_: bool = Depends(verify_credentials)):
    return kb_service.load_entries()


@router.post("/kb")
async def create_kb(item: KBItem, _: bool = Depends(verify_credentials)):
    return kb_service.create_entry(item)


@router.put("/kb/{kb_id}")
async def update_kb(kb_id: str, item: KBItem, _: bool = Depends(verify_credentials)):
    result = kb_service.update_entry(kb_id, item)
    if result is None:
        raise HTTPException(status_code=404, detail="KB item not found")
    return result


@router.delete("/kb/{kb_id}")
async def delete_kb(kb_id: str, _: bool = Depends(verify_credentials)):
    success = kb_service.delete_entry(kb_id)
    if not success:
        raise HTTPException(status_code=404, detail="KB item not found")
    return {"status": "ok"}
