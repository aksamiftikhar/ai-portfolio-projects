import json

from fastapi import APIRouter, Response, UploadFile

from apps.api.dependencies import (
    FileInspectionServiceDependency,
)

from packages.modules.file_inspection.service import MAX_FILE_SIZE_BYTES

router = APIRouter(
    prefix="/files",
    tags=["files"],
)

async def _inspect_uploaded_file(
    file: UploadFile,
    service: FileInspectionServiceDependency,
) -> dict[str, object]:
    content = await file.read(MAX_FILE_SIZE_BYTES + 1)

    return service.inspect(
        filename=file.filename,
        content_type=file.content_type,
        content=content,
    )

@router.post("/inspect")
async def inspect_file(
    file: UploadFile,
    service: FileInspectionServiceDependency,
) -> dict[str, object]:
    return await _inspect_uploaded_file(file, service)


@router.post("/inspect/export")
async def export_file_inspection(
    file: UploadFile,
    service: FileInspectionServiceDependency,
) -> Response:
    result = await _inspect_uploaded_file(file, service)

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

