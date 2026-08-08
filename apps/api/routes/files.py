import json

from fastapi import APIRouter, Response, UploadFile

from packages.modules.file_inspection.service import (
    MAX_FILE_SIZE_BYTES,
    FileInspectionService,
)

router = APIRouter(
    prefix="/files",
    tags=["files"],
)

service = FileInspectionService()


async def _inspect_uploaded_file(file: UploadFile) -> dict[str, object]:
    content = await file.read(MAX_FILE_SIZE_BYTES + 1)

    return service.inspect(
        filename=file.filename,
        content_type=file.content_type,
        content=content,
    )


@router.post("/inspect")
async def inspect_file(file: UploadFile) -> dict[str, object]:
    return await _inspect_uploaded_file(file)


@router.post("/inspect/export")
async def export_file_inspection(file: UploadFile) -> Response:
    result = await _inspect_uploaded_file(file)

    content = json.dumps(
        result,
        indent=2,
    )

    return Response(
        content=content,
        media_type="application/json",
        headers={
            "Content-Disposition": (
                'attachment; filename="inspection-result.json"'
            ),
        },
    )
