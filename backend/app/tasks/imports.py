from app.core.celery import celery_app


@celery_app.task(name="imports.parse_file")
def parse_file(import_id: str) -> dict[str, str]:
    return {"import_id": import_id, "status": "queued"}


@celery_app.task(name="imports.infer_columns")
def infer_columns(import_id: str) -> dict[str, str]:
    return {"import_id": import_id, "status": "pending"}


@celery_app.task(name="imports.validate_rows")
def validate_rows(import_id: str, chunk_no: int) -> dict[str, str | int]:
    return {"import_id": import_id, "chunk_no": chunk_no, "status": "pending"}


@celery_app.task(name="imports.dedupe_rows")
def dedupe_rows(import_id: str) -> dict[str, str]:
    return {"import_id": import_id, "status": "pending"}


@celery_app.task(name="imports.commit_contacts")
def commit_contacts(import_id: str) -> dict[str, str]:
    return {"import_id": import_id, "status": "pending"}
