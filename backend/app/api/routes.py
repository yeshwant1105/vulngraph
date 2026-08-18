from fastapi import APIRouter, HTTPException, Query

from app.services.graph_service import (
    get_related_vulnerabilities,
    get_vulnerability,
    get_vulnerabilities,
    get_vendors,
)


router = APIRouter()


@router.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "service": "VulnGraph API",
    }


@router.get("/vendors")
def vendors() -> list[dict]:
    try:
        return get_vendors()
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Database unavailable: {exc}",
        )


@router.get("/vulnerabilities")
def vulnerabilities(
    severity: str | None = Query(default=None),
    vendor_id: str | None = Query(default=None),
) -> list[dict]:
    try:
        return get_vulnerabilities(
            severity=severity,
            vendor_id=vendor_id,
        )
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Database unavailable: {exc}",
        )


@router.get("/vulnerabilities/{vulnerability_id}")
def vulnerability(vulnerability_id: str) -> dict:
    try:
        result = get_vulnerability(vulnerability_id)

        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Vulnerability not found",
            )

        return result

    except HTTPException:
        raise

    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Database unavailable: {exc}",
        )


@router.get("/vulnerabilities/{vulnerability_id}/related")
def related_vulnerabilities(
    vulnerability_id: str,
) -> list[dict]:
    try:
        return get_related_vulnerabilities(vulnerability_id)

    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Database unavailable: {exc}",
        )