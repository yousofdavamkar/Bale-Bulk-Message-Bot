from fastapi import APIRouter, UploadFile, status


router = APIRouter()


@router.post("", status_code=status.HTTP_202_ACCEPTED)
def create_import(file: UploadFile) -> dict[str, str]:
    return {
        "file_name": file.filename or "unknown",
        "status": "uploaded",
        "next_step": "map_columns",
    }


@router.get("/{import_id}")
def get_import(import_id: str) -> dict[str, str]:
    return {"import_id": import_id, "status": "pending_implementation"}


@router.get("/{import_id}/preview")
def preview_import(import_id: str) -> dict[str, str]:
    return {"import_id": import_id, "status": "pending_implementation"}
