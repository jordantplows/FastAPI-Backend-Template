import contextlib
import typing

import fastapi
import loguru

from src.repository.events import dispose_db_connection, initialize_db_connection


@contextlib.asynccontextmanager
async def lifespan(backend_app: fastapi.FastAPI) -> typing.AsyncIterator[None]:
    await initialize_db_connection(backend_app=backend_app)
    yield
    try:
        await dispose_db_connection(backend_app=backend_app)
    except Exception:
        loguru.logger.exception("Error during shutdown")
