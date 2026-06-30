// ==========================================
// InterviewIQ-AI
// Loading Page
// ==========================================

const interview = JSON.parse(
    localStorage.getItem("interview")
);

if (!interview || !interview.interview_id) {

    showToast(
        "Interview not found.",
        "error"
    );

    setTimeout(() => {

        window.location.href = "setup.html";

    }, 1000);

}

else {

    setTimeout(() => {

        window.location.replace("final.html");

    }, 2500);

}
