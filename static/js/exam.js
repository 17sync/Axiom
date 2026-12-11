(() => {
  const timer = document.querySelector("#exam-timer");
  const form = document.querySelector("#exam-form");
  if (!timer || !form) return;

  const deadline = new Date(timer.dataset.deadline.replace(" ", "T") + "Z");
  const timerValue = document.querySelector("#timer-value");
  const timerMessage = document.querySelector("#timer-message");
  const saveStatus = document.querySelector("#save-status");
  const answeredCount = document.querySelector("#answered-count");
  const jumps = [...document.querySelectorAll(".question-jump")];
  let expired = false;

  function updateTimer() {
    const seconds = Math.max(0, Math.floor((deadline.getTime() - Date.now()) / 1000));
    const minutes = Math.floor(seconds / 60);
    timerValue.textContent = `${String(minutes).padStart(2, "0")}:${String(seconds % 60).padStart(2, "0")}`;
    if (seconds <= 300 && seconds > 0) {
      timer.classList.add("warning");
      timerMessage.textContent = "Five minutes or less remaining.";
    }
    if (seconds === 0 && !expired) {
      expired = true;
      timer.classList.add("expired");
      timerMessage.textContent = "Time is up. Submitting...";
      form.submit();
    }
  }

  function updateProgress() {
    const answered = document.querySelectorAll(".option-card input:checked").length;
    answeredCount.textContent = `${answered}/${jumps.length}`;
    document.querySelectorAll(".option-card").forEach((card) => {
      card.classList.toggle("selected", card.querySelector("input").checked);
    });
    jumps.forEach((jump, index) => {
      const question = document.querySelector(`#question-${index + 1}`);
      jump.classList.toggle("answered", Boolean(question?.querySelector("input:checked")));
    });
  }

  async function saveAnswer(input) {
    saveStatus.textContent = "Saving...";
    saveStatus.className = "save-status saving";
    try {
      const response = await fetch(`/quiz/attempts/${input.dataset.attemptId || window.examAttemptId}/answers`, {
        method: "POST", headers: { "Content-Type": "application/json", "X-CSRFToken": document.querySelector('meta[name="csrf-token"]').content },
        body: JSON.stringify({ question_id: input.dataset.questionId, selected_option: input.value })
      });
      if (!response.ok) throw new Error("Unable to save answer");
      saveStatus.textContent = "All changes saved";
      saveStatus.className = "save-status saved";
    } catch (_error) {
      saveStatus.textContent = "Could not save — try again";
      saveStatus.className = "save-status saving";
    }
  }

  document.querySelectorAll(".option-card input").forEach((input) => {
    input.dataset.attemptId = form.action.match(/attempts\/(\d+)/)?.[1] || "";
    input.addEventListener("change", () => { updateProgress(); saveAnswer(input); });
  });
  jumps.forEach((jump) => jump.addEventListener("click", () => document.getElementById(jump.dataset.target)?.scrollIntoView({ behavior: "smooth", block: "start" })));
  form.addEventListener("submit", (event) => {
    if (!expired && !window.confirm("Submit this examination? You will not be able to change your answers afterward.")) event.preventDefault();
  });
  updateProgress();
  updateTimer();
  window.setInterval(updateTimer, 1000);
})();
