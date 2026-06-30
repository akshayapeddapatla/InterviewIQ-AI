// ==========================================
// InterviewIQ-AI
// Final Dashboard
// ==========================================



async function loadReport() {

    const interview = JSON.parse(
        localStorage.getItem("interview")
    );

    if (!interview) {

        alert("Interview not found.");

        window.location.href = "setup.html";

        return;

    }

    try {

        const response = await fetch(

            `${API_BASE}/report/final`,

            {

                method: "POST",

                headers: {

                    "Content-Type": "application/json"

                },

                body: JSON.stringify({

                    interview_id: interview.interview_id

                })

            }

        );

        if (!response.ok) {

            throw new Error("Unable to load report.");

        }

        const report = await response.json();

        console.log(report);

        loadDashboard(report);

    }

    catch (error) {

        console.error(error);

        alert("Unable to load report.");

    }

}

loadReport();
// ==========================================
// Load Dashboard
// ==========================================

function loadDashboard(report){

    document.getElementById("candidateName").innerText =
    report.candidate_name;

    document.getElementById("role").innerText =
    report.role;

    document.getElementById("difficulty").innerText =
    report.difficulty;

    document.getElementById("questionsAnswered").innerText =
    report.total_questions;

    document.getElementById("overallScore").innerText =
    report.average_score.toFixed(1) + "%";

    document.getElementById("recommendation").innerText =
    report.recommendation;

    createDonutChart(report);

    createBarChart(report);

    loadStrengths(report.strengths);

    loadWeaknesses(report.weaknesses);

}
// ==========================================
// Donut Chart
// ==========================================

// ==========================================
// Performance Distribution
// ==========================================

function createDonutChart(report) {

    const ctx = document
        .getElementById("pieChart")
        .getContext("2d");

    let excellent = 0;
    let good = 0;
    let improvement = 0;

    // Since topic_analysis is an object
    const scores = Object.values(report.topic_analysis);

    scores.forEach(score => {

        if (score >= 80) {

            excellent++;

        }

        else if (score >= 60) {

            good++;

        }

        else {

            improvement++;

        }

    });

    new Chart(ctx, {

        type: "doughnut",

        data: {

            labels: [

                "Excellent",

                "Good",

                "Needs Improvement"

            ],

            datasets: [

                {

                    data: [

                        excellent,

                        good,

                        improvement

                    ],

                    backgroundColor: [

                        "#22C55E",

                        "#FACC15",

                        "#EF4444"

                    ],

                    borderWidth: 0,

                    hoverOffset: 8

                }

            ]

        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            cutout: "70%",

            plugins: {

                legend: {

                    position: "bottom",

                    labels: {

                        color: "#FFFFFF",

                        font: {

                            size: 14

                        }

                    }

                }

            },

            animation: {

                animateRotate: true,

                duration: 1500

            }

        }

    });

}


// ==========================================
// Topic Analysis
// ==========================================

function createBarChart(report) {

    const ctx = document
        .getElementById("barChart")
        .getContext("2d");

    const labels = Object.keys(report.topic_analysis);

    const values = Object.values(report.topic_analysis);

    new Chart(ctx, {

        type: "bar",

        data: {

            labels: labels,

            datasets: [

                {

                    label: "Score",

                    data: values,

                    backgroundColor: [

                        "#3B82F6",
                        "#8B5CF6",
                        "#22C55E",
                        "#F59E0B",
                        "#EF4444",
                        "#06B6D4",
                        "#EC4899",
                        "#84CC16",
                        "#6366F1",
                        "#14B8A6"

                    ],

                    borderRadius: 8,

                    barThickness: 35

                }

            ]

        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            plugins: {

                legend: {

                    display: false

                }

            },

            scales: {

                y: {

                    beginAtZero: true,

                    max: 100,

                    ticks: {

                        stepSize: 20,

                        color: "#CBD5E1"

                    },

                    grid: {

                        color: "rgba(255,255,255,.08)"

                    }

                },

                x: {

                    ticks: {

                        color: "#FFFFFF"

                    },

                    grid: {

                        display: false

                    }

                }

            },

            animation: {

                duration: 1500

            }

        }

    });

}
// ==========================================
// Strengths
// ==========================================

function loadStrengths(strengths){

    const list =
    document.getElementById("strengths");

    list.innerHTML = "";

    strengths.forEach(item=>{

        const li =
        document.createElement("li");

        li.innerHTML =
        "✅ " + item;

        list.appendChild(li);

    });

}



// ==========================================
// Weaknesses
// ==========================================

function loadWeaknesses(weaknesses){

    const list =
    document.getElementById("weakness");

    list.innerHTML = "";

    weaknesses.forEach(item=>{

        const li =
        document.createElement("li");

        li.innerHTML =
        "⚠️ " + item;

        list.appendChild(li);

    });

}
// ==========================================
// Restart
// ==========================================

document

document
.getElementById("restartBtn")
.addEventListener("click", () => {

    // Clear previous interview data
    localStorage.removeItem("interview");

    // Go back to Home Page
    window.location.href = "index.html";

});