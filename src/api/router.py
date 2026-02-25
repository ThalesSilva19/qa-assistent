from fastapi import APIRouter, Depends

from api.dependencies import get_use_case
from api.request import QuestionRequest
from application.question_and_answer_use_case import QuestionAndAnswerUseCase

router = APIRouter(prefix="/api")


@router.post("/question-and-answer")
def question_and_answer(
    request: QuestionRequest,
    use_case: QuestionAndAnswerUseCase = Depends(get_use_case),
):
    return use_case.execute(question=request.question)
