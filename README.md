### Projeto Medway

Aqui nesse repositório temos um projeto Django básico, já configurado para uso.

Para rodar o projeto, deve-se ter o docker e ligado instalado no computador.

Para configurár o projeto, pode-se rodar o comando:

`docker compose up --build`.

Isso deve inicializá-lo na porta 8000.

Ele já vai vir com alguns modelos, alguns inclusives já populados com dados de teste, 
para facilitar o desenvolvimento.

Com o projeto rodando, para acessar o container do docker, pode-se abrir outro terminal e rodar:

`docker exec -it medway-api bash`

Uma vez dentro do container, pode-se criar um usuário/estudante com o comando:

`python manage.py createsuperuser`

E utilizar essas credenciais para acessar o admin em http://0.0.0.0:8000/admin/.



# Medway API - Teste de Vaga

## Funcionalidades Implementadas

- `submit_exam`: envia respostas de um aluno para uma prova
- `exam_results`: retorna acertos, erros e porcentagem de acerto
- Validação para que o aluno só possa enviar alternativas A/B/C/D
- Retorna a letra da alternativa escolhida (`A`, `B`, `C` ou `D`)

---

Tutorial de Teste
1 - Enviar respostas (teste)

Abra o Thunder Client ou Postman.

Faça um POST para:

http://localhost:8000/exam/submit-exam/


Headers:

Content-Type: application/json


Body (JSON de exemplo):

{
    "student_id": 1,
    "exam_id": 2,
    "answers": [
        {"question_id": 10, "selected_option_id": 5},
        {"question_id": 11, "selected_option_id": 6},
        {"question_id": 12, "selected_option_id": 7}
    ]
}



Clique em Send.

Se tudo estiver ok, vai retornar:

{
    "status": "ok",
    "answers": [
        {"question_id": 10, "selected_option_id": 5, "selected_option_letter": "A", "is_correct": true},
        {"question_id": 11, "selected_option_id": 6, "selected_option_letter": "B", "is_correct": false}
    ]
}


2- Resultados
Faça um GET no endpoint exam_results:

http://localhost:8000/exam/exam-results/1/2/


Vai retornar algo semelhante a isto abaixo:

{
    "total_questions": 3,
    "correct_answers": 2,
    "percentage": 66.67,
    "details": [
        {
            "question_id": 10,
            "question_content": "Qual a capital da França?",
            "selected_option_id": 5,
            "selected_option_letter": "A",
            "is_correct": true
        }
    ]
}