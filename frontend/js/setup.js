// ==========================================
// InterviewIQ-AI
// Setup Page
// ==========================================

// ==========================================
// Elements
// ==========================================

const setupForm = document.getElementById("setupForm");
const candidateName = document.getElementById("candidateName");
const role = document.getElementById("role");
const difficulty = document.getElementById("difficulty");
const questions = document.getElementById("questions");

// ==========================================
// Start Interview
// ==========================================

setupForm.addEventListener("submit", startInterview);

// ==========================================
// Start Interview Function
// ==========================================

async function startInterview(e) {
    e.preventDefault();

    const name = candidateName.value.trim();
    const selectedRole = role.value;
    const selectedDifficulty = difficulty.value.toLowerCase();
    const totalQuestions = parseInt(questions.value);

    // ======================================
    // Validation
    // ======================================

    if (name === "") {
        showToast("Please enter your name.", "warning");
        candidateName.focus();
        return;
    }

    if (!selectedRole) {
        showToast("Please select a role.", "warning");
        role.focus();
        return;
    }

    if (!selectedDifficulty) {
        showToast("Please select difficulty.", "warning");
        difficulty.focus();
        return;
    }

    if (isNaN(totalQuestions) || totalQuestions <= 0) {
        showToast("Invalid number of questions.", "warning");
        return;
    }

    // ======================================
    // Disable Button
    // ======================================

    const startButton = document.querySelector(".start-btn");
    startButton.disabled = true;
    startButton.innerHTML = `<i class="fa-solid fa-spinner fa-spin"></i> Starting Interview...`;

    showToast("Preparing your AI interview...", "info");

    try {
        // Remove previous interview (if any)
        localStorage.removeItem("interview");

        const response = await fetch(`${API_BASE}/interview/start`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                candidate_name: name,
                role: selectedRole,
                difficulty: selectedDifficulty,
                total_questions: totalQuestions
            })
        });

        if (!response.ok) {
            const errorText = await response.text();
            console.error(errorText);
            throw new Error("Unable to start interview.");
        }

        const interview = await response.json();

        console.log("STEP 1");
        console.log(interview);
        console.log("STEP 2");

        localStorage.setItem("interview", JSON.stringify(interview));

        console.log("STEP 3");

        window.location.href = "interview.html";

        console.log("STEP 4");
    } catch (error) {
        console.error(error);
        showToast("Unable to start interview.", "error");
    } finally {
        startButton.disabled = false;
        startButton.innerHTML = `Start Interview <i class="fa-solid fa-arrow-right"></i>`;
    }
}

// ==========================================
// Auto Focus
// ==========================================

window.onload = function () {
    candidateName.focus();
};

// ==========================================
// End of File
// ==========================================
