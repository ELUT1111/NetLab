"""Flow simulation service: deep copy, configurable delay, error handling."""

import asyncio
import copy
import logging

from fastapi import WebSocket

from app.config import AppConfig
from app.services.data_service import DataService

logger = logging.getLogger(__name__)


class FlowSimulationService:
    """Runs the data flow simulation over a WebSocket connection."""

    def __init__(self, config: AppConfig, data_service: DataService) -> None:
        self._delay = config.flow_step_delay
        self._data_service = data_service

    async def run_simulation(self, websocket: WebSocket, message: str, mode: str = "osi") -> None:
        """Send flow simulation steps one by one via WebSocket."""
        steps = copy.deepcopy(self._data_service.get_flow_steps_by_mode(mode))
        steps[0]["user_message"] = message

        total = len(steps)
        for i, step in enumerate(steps):
            await websocket.send_json({
                "type": "flow_step",
                "step": step,
                "current": i + 1,
                "total": total,
                "progress": round((i + 1) / total * 100),
            })
            await asyncio.sleep(self._delay)

        await websocket.send_json({
            "type": "flow_complete",
            "message": f"数据 '{message}' 已成功从发送端传输到接收端！",
        })
