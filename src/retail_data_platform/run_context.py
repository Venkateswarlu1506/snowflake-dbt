
from contextvars import ContextVar, Token
from uuid import uuid4


run_id_context: ContextVar[str] = ContextVar(
    "run_id",
    default="NO-RUN-ID",
)

correlation_id_context: ContextVar[str] = ContextVar(
    "correlation_id",
    default="NO-CORRELATION-ID",
)


def generate_run_id() -> str:
    """Generate a unique ID for a pipeline execution."""
    return str(uuid4())


def generate_correlation_id() -> str:
    """Generate a unique ID for a business workflow."""
    return str(uuid4())


def set_run_id(run_id: str) -> Token:
    """Set the run ID for the current execution context."""
    return run_id_context.set(run_id)


def get_run_id() -> str:
    """Get the run ID for the current execution context."""
    return run_id_context.get()


def reset_run_id(token: Token) -> None:
    """Restore the previous run ID context."""
    run_id_context.reset(token)


def set_correlation_id(correlation_id: str) -> Token:
    """Set the correlation ID for the current execution context."""
    return correlation_id_context.set(correlation_id)


def get_correlation_id() -> str:
    """Get the correlation ID for the current execution context."""
    return correlation_id_context.get()


def reset_correlation_id(token: Token) -> None:
    """Restore the previous correlation ID context."""
    correlation_id_context.reset(token)
