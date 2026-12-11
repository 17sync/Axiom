async function saveAnswer(attemptId, questionId, selectedOption) {
  await fetch(`/quiz/attempts/${attemptId}/answers`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question_id: questionId, selected_option: selectedOption })
  });
}

