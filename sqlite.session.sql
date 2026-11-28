SELECT *
FROM polls_question
    INNER JOIN polls_choice ON polls_question.id = polls_choice.id