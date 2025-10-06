# exam/views.py
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Exam, Answer
from question.models import Question, Alternative
from student.models import Student

# Mapeamento de número da opção para letra
OPTION_MAP = {1: 'A', 2: 'B', 3: 'C', 4: 'D'}

@api_view(['POST'])
def submit_exam(request):
    """
    Payload esperado:
    {
        "student_id": 1,
        "exam_id": 2,
        "answers": [
            {"question_id": 10, "selected_option_id": 5},
            {"question_id": 11, "selected_option_id": 9},
            ...
        ]
    }
    """
    student = Student.objects.get(id=request.data['student_id'])
    exam = Exam.objects.get(id=request.data['exam_id'])
    answers_data = request.data['answers']

    created_answers = []

    for a in answers_data:
        question = Question.objects.get(id=a['question_id'])
        selected_option = Alternative.objects.get(id=a['selected_option_id'])

        # Validação: somente A/B/C/D
        if selected_option.option not in OPTION_MAP:
            return Response(
                {"error": f"Opção inválida para a questão {question.id}. Só A, B, C ou D são permitidas."},
                status=400
            )

        is_correct = selected_option.is_correct

        answer, created = Answer.objects.update_or_create(
            student=student,
            exam=exam,
            question=question,
            defaults={
                'selected_option': selected_option,
                'is_correct': is_correct
            }
        )

        created_answers.append({
            "question_id": question.id,
            "selected_option_id": selected_option.id,
            "selected_option_letter": OPTION_MAP[selected_option.option],
            "is_correct": is_correct
        })

    return Response({"status": "ok", "answers": created_answers})


@api_view(['GET'])
def exam_results(request, student_id, exam_id):
    answers = Answer.objects.filter(student_id=student_id, exam_id=exam_id)

    total_questions = answers.count()
    total_correct = answers.filter(is_correct=True).count()
    percentage = (total_correct / total_questions) * 100 if total_questions > 0 else 0

    details = [
        {
            "question_id": a.question.id,
            "question_content": a.question.content,
            "selected_option_id": a.selected_option.id,
            "selected_option_content": a.selected_option.content,
            "selected_option_letter": OPTION_MAP[a.selected_option.option],
            "is_correct": a.is_correct
        } for a in answers
    ]

    return Response({
        "total_questions": total_questions,
        "correct_answers": total_correct,
        "percentage": percentage,
        "details": details
    })
