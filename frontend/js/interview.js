// ==========================================
// InterviewIQ-AI
// Interview Page
// ==========================================

// ==========================================
// Load Interview
// ==========================================

const interview = JSON.parse(localStorage.getItem("interview"));

if (!interview) {

    alert("Interview not found.");

    window.location.href = "setup.html";

    throw new Error("Interview not found");

}

// ==========================================
// Variables
// ==========================================

let interviewId = interview.interview_id;

let currentQuestion = interview.question;

let totalQuestions = interview.total_questions;

let isSubmitting = false;

let minutes = 15;

let seconds = 0;

let timerInterval;
let inactivityTimer;

// ==========================================
// Elements
// ==========================================

const questionText =
document.getElementById("questionText");

const topic =
document.getElementById("topic");

const questionNumber =
document.getElementById("questionNumber");

const totalQuestionText =
document.getElementById("totalQuestions");

const progressFill =
document.getElementById("progressFill");

const answerBox =
document.getElementById("answer");

const submitBtn =
document.getElementById("submitBtn");

const timer =
document.getElementById("timer");

const wordCount =
document.getElementById("wordCount");

const candidateName =
document.getElementById("candidateName");

const statusMessage =
document.getElementById("statusMessage");

// ==========================================
// Initial Load
// ==========================================

candidateName.innerText =
interview.candidate_name;

totalQuestionText.innerText =
totalQuestions;

loadQuestion();

// startTimer();

function loadQuestion() {

    // Stop previous timer
    clearInterval(timerInterval);

    // Reset timer
    minutes = 15;
    seconds = 0;

    timer.innerText = "15:00";

    // Start timer again
    startTimer();

    questionText.innerText =
        currentQuestion.question;

    topic.innerText =
        currentQuestion.topic;

    questionNumber.innerText =
        currentQuestion.question_order;

    const progress =
        (currentQuestion.question_order / totalQuestions) * 100;

    progressFill.style.width = progress + "%";

    answerBox.value = "";
    clearTimeout(inactivityTimer);

    wordCount.innerText = "0";

    statusMessage.innerHTML = "";

    answerBox.focus();

}
// ==========================================
// Inactivity Reminder
// ==========================================

function resetInactivityTimer() {

    clearTimeout(inactivityTimer);

    inactivityTimer = setTimeout(() => {

        showToast(
            "You have been inactive for 12 seconds.",
            "info"
        );

    }, 12000);

}
// ==========================================
// Word Counter
// ==========================================

answerBox.addEventListener(

    "input",

    () => {

        const words =

            answerBox.value

            .trim()

            .split(/\s+/)

            .filter(word => word.length > 0);

        wordCount.innerText =

            answerBox.value.trim() === ""

            ? 0

            : words.length;

        resetInactivityTimer();

    }

);

// ==========================================
// Timer
// ==========================================

function startTimer() {

    timerInterval = setInterval(() => {

        if (seconds === 0) {

            if (minutes === 0) {

                clearInterval(timerInterval);

                showToast(

                    "Time is up. Submitting answer...",

                    "warning"

                );

                submitAnswer();

                return;

            }

            minutes--;

            seconds = 59;

        }

        else {

            seconds--;

        }

        timer.innerText =

            `${String(minutes).padStart(2, "0")}:${String(seconds).padStart(2, "0")}`;

    }, 1000);

}

// ==========================================
// Submit Button
// ==========================================

submitBtn.addEventListener(

    "click",

    submitAnswer

);
// ==========================================
// Submit Answer
// ==========================================

async function submitAnswer() {

    if (isSubmitting) return;

    const answer = answerBox.value.trim();

    if (answer === "") {

        showToast(
            "Please enter your answer.",
            "warning"
        );

        return;

    }

    isSubmitting = true;

    submitBtn.disabled = true;

    submitBtn.innerHTML =

        `<i class="fa-solid fa-floppy-disk"></i>
        Saving...`;

    statusMessage.innerHTML =

        `<i class="fa-solid fa-spinner fa-spin"></i>
        Saving your answer...`;

    try {

        const response = await fetch(

            `${API_BASE}/evaluation/submit-answer`,

            {

                method: "POST",

                headers: {

                    "Content-Type": "application/json"

                },

                body: JSON.stringify({

                    interview_id: interviewId,

                    question_id: currentQuestion.question_id,

                    user_answer: answer

                })

            }

        );

        if (!response.ok) {

            throw new Error(
                "Unable to save answer."
            );

        }

        const result = await response.json();
        console.log(result);
        

        // ----------------------------
        // Interview Completed
        // ----------------------------

        if (result.completed) {

            showToast(
                "Interview completed!",
                "success"
            );

            localStorage.setItem(
                "interview",
                JSON.stringify({
                    ...interview,
                    completed: true
                })
            );

            console.log("Before redirect");
            window.location.href = "./loading.html";
            console.log("After redirect");

            return;

        }

        // ----------------------------
        // Load Next Question
        // ----------------------------

        currentQuestion =
            result.next_question;

        interview.question =
            currentQuestion;

        localStorage.setItem(
            "interview",
            JSON.stringify(interview)
        );

        loadQuestion();

        showToast(
            "Answer saved successfully.",
            "success"
        );

    }

    catch (error) {

        console.error(error);

        showToast(

            "Unable to save answer.",

            "error"

        );

    }

    finally {

        submitBtn.disabled = false;

        submitBtn.innerHTML =

            `Submit Answer
            <i class="fa-solid fa-arrow-right"></i>`;

        statusMessage.innerHTML = "";

        isSubmitting = false;

    }

}

// ==========================================
// Keyboard Shortcut
// Ctrl + Enter = Submit
// ==========================================

answerBox.addEventListener(

    "keydown",

    function (e) {

        if (

            e.ctrlKey &&

            e.key === "Enter"

        ) {

            e.preventDefault();

            submitAnswer();

        }

    }

);

// ==========================================
// Prevent F5
// ==========================================

document.addEventListener(

    "keydown",

    function (e) {

        if (e.key === "F5") {

            e.preventDefault();

        }

        if (

            e.ctrlKey &&

            e.key.toLowerCase() === "r"

        ) {

            e.preventDefault();

        }

    }

);

// ==========================================
// End of File
// ==========================================
