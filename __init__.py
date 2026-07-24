"""time-injector v1.0.0 — Per-turn timestamp injection via pre_llm_call.

Injects a minute-level timestamp into the user message before every LLM API
call. Uses the pre_llm_call hook's native context-injection mechanism, which is:

- Ephemeral: injected at API-call time only, never persisted to session DB
- Cache-safe: targets the user message (not the system prompt), preserving
  the stable prompt-cache prefix
- Zero-cost: no extra API calls, no model dependency

The timestamp format is compact and informative:

    [Current time: 2026-07-24 09:48 CST]

Intentionally NOT placed in the system prompt — see Hermes plugin docs
(plugins.py L1900-1910) and conversation_loop.py L880-903 for rationale.
"""

from __future__ import annotations

import logging
from datetime import datetime
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from hermes_cli.plugins import PluginContext

logger = logging.getLogger(__name__)


def _get_local_now() -> datetime:
    """Return the current time in the local system timezone."""
    return datetime.now().astimezone()


def _on_pre_llm_call(**kwargs: Any) -> dict | None:
    """Inject current time into the user message context.

    Returns:
        dict with "context" key, or None if time retrieval fails.
    """
    try:
        now = _get_local_now()
        ts = now.strftime("%Y-%m-%d %H:%M %Z")
        return {"context": f"[Current time: {ts}]"}
    except Exception:
        logger.warning("time-injector: failed to get current time", exc_info=True)
        return None


def register(ctx: PluginContext) -> None:
    """Register the pre_llm_call hook."""
    ctx.register_hook("pre_llm_call", _on_pre_llm_call)
    logger.info("time-injector v1.0.0 registered (pre_llm_call hook)")
