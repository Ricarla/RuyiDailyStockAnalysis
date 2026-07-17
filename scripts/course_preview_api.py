"""Local, deterministic API fixture for course screenshots only.

This helper does not replace the production FastAPI application and must not be
used as a source of investment information. It only supplies the minimal Web UI
contracts needed to preview the branded homepage without model credentials.
"""

from __future__ import annotations

from datetime import datetime

import uvicorn
from fastapi import FastAPI, Response


app = FastAPI(title="ClarityStock course preview API")
preview_report_enabled = False


def _history_item() -> dict:
    return {
        "id": 1,
        "query_id": "course-preview-600519",
        "stock_code": "600519",
        "stock_name": "贵州茅台",
        "report_type": "detailed",
        "sentiment_score": 78,
        "operation_advice": "观察",
        "created_at": "2026-07-17T10:30:00+08:00",
    }


@app.get("/api/v1/auth/status")
def auth_status() -> dict:
    return {
        "authEnabled": False,
        "loggedIn": True,
        "passwordSet": False,
        "passwordChangeable": False,
        "setupState": "no_password",
    }


@app.get("/api/v1/history")
def history(report_type: str | None = None, page: int = 1, limit: int = 20) -> dict:
    items = [] if report_type == "market_review" or not preview_report_enabled else [_history_item()]
    return {"total": len(items), "page": page, "limit": limit, "items": items}


@app.get("/api/v1/history/stocks")
def history_stocks() -> dict:
    items = []
    if preview_report_enabled:
        items = [{**_history_item(), "analysis_count": 1, "last_analysis_time": _history_item()["created_at"]}]
    return {"total": len(items), "items": items}


@app.get("/api/v1/history/{record_id}")
def history_detail(record_id: int) -> dict:
    return {
        "meta": {
            "id": record_id,
            "query_id": "course-preview-600519",
            "stock_code": "600519",
            "stock_name": "贵州茅台",
            "report_type": "detailed",
            "report_language": "zh",
            "created_at": "2026-07-17T10:30:00+08:00",
        },
        "summary": {
            "analysis_summary": "示例数据：核心经营韧性较强，短期仍需关注估值与市场波动。",
            "operation_advice": "保持观察，等待更清晰的价格信号",
            "trend_prediction": "中期震荡，关注量价确认",
            "sentiment_score": 78,
        },
    }


@app.get("/api/v1/history/{record_id}/news")
def history_news(record_id: int) -> dict:
    return {"total": 0, "items": []}


@app.get("/api/v1/history/{record_id}/diagnostics")
def history_diagnostics(record_id: int) -> dict:
    return {
        "status": "degraded",
        "status_label": "演示数据",
        "reason": "课程截图预览，不代表实时分析结论",
        "components": {},
        "copy_text": "course preview fixture",
    }


@app.get("/api/v1/analysis/tasks")
def analysis_tasks() -> dict:
    return {"total": 0, "pending": 0, "processing": 0, "tasks": []}


@app.get("/api/v1/analysis/tasks/stream")
def task_stream() -> Response:
    return Response(status_code=204)


@app.get("/api/v1/stocks/watchlist")
def watchlist() -> dict:
    return {"stock_codes": ["600519", "000858", "AAPL"] if preview_report_enabled else []}


@app.get("/api/v1/agent/skills")
def agent_skills() -> dict:
    return {"skills": [], "default_skill_id": ""}


@app.get("/api/v1/system/config/setup/status")
def setup_status() -> dict:
    return {
        "is_complete": True,
        "ready_for_smoke": True,
        "required_missing_keys": [],
        "next_step_key": None,
        "checks": [],
    }


@app.get("/api/v1/alphasift/status")
def alphasift_status() -> dict:
    return {"enabled": False, "available": False, "install_spec_is_default": True}


@app.post("/api/v1/demo/load")
def load_preview_report() -> dict:
    global preview_report_enabled
    preview_report_enabled = True
    return {"loaded": True, "stock_code": "600519", "generated_at": datetime.now().isoformat()}


@app.post("/api/v1/demo/reset")
def reset_preview_report() -> dict:
    global preview_report_enabled
    preview_report_enabled = False
    return {"loaded": False}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
