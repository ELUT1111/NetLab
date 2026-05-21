"""WebSocket route for data flow simulation."""

import json
import logging

from fastapi import APIRouter, Depends, WebSocket, WebSocketDisconnect

from app.dependencies import get_flow_service
from app.services.flow_service import FlowSimulationService

logger = logging.getLogger(__name__)
router = APIRouter(tags=["websocket"])


@router.websocket("/ws/flow")
async def ws_flow(
    websocket: WebSocket,
    flow_svc: FlowSimulationService = Depends(get_flow_service),
):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            msg = json.loads(data)
            if msg.get("action") == "start":
                user_message = msg.get("message", "Hello, Network!")
                mode = msg.get("mode", "osi")
                await flow_svc.run_simulation(websocket, user_message, mode)
    except WebSocketDisconnect:
        logger.debug("WebSocket client disconnected")
    except json.JSONDecodeError:
        logger.warning("Received invalid JSON over WebSocket")
        await websocket.close(code=1003)
    except Exception:
        logger.exception("Unexpected error in WebSocket handler")
        await websocket.close(code=1011)
