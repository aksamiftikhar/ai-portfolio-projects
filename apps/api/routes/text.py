from fastapi import FastAPI, Request, Response, APIRouter
from api.schemas.text import TextSummarizationRequest, TextSummarizationResponse
from packages.modules.text_inspection.service import TextInspectionService
from api.dependencies import TextInspectionServiceDependency

router = APIRouter(
    prefix="/text",
    tags=["text"],
)

service = TextInspectionService()

@router.post("/summarize", response_model=TextSummarizationResponse)
async def summarize(request: TextSummarizationRequest, 
                    service: TextInspectionServiceDependency) -> TextSummarizationResponse:
    data = request.text
    num_sentances = request.max_sentences

    result = service.summarize(data, num_sentances)

    return TextSummarizationResponse(
        summary=result, 
        original_character_count=len(data)
    )
    

    