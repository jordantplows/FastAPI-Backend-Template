import fastapi

router = fastapi.APIRouter(prefix="/health", tags=["health"])


@router.get(
    path="",
    name="health:check",
    status_code=fastapi.status.HTTP_200_OK,
)
async def health_check() -> dict[str, str]:
    return {"status": "healthy"}
