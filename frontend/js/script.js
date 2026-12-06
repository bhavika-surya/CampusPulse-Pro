// ==========================================
// CAMPUSPULSE PRO - JAVASCRIPT
// ==========================================


// 1. CHECK BACKEND CONNECTION
async function checkBackendConnection() {
    try {
        const response = await fetch("/api/health");
        const result = await response.json();

        console.log("Backend Connection:", result);

    } catch (error) {
        console.error("Backend Connection Failed:", error);
    }
}


// 2. SUBMIT A CAMPUS ISSUE
const issueForm = document.getElementById("issueForm");

issueForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const issue = {
        studentName: document.getElementById("studentName").value.trim(),
        title: document.getElementById("issueTitle").value.trim(),
        category: document.getElementById("category").value,
        location: document.getElementById("location").value.trim(),
        description: document.getElementById("description").value.trim(),
        status: "Pending"
    };

    try {

        const response = await fetch("/api/issues", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(issue)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.message || "Issue submission failed");
        }

        console.log("New Issue Submitted:", result.received_issue);

        if (result.duplicate_detection.duplicate) {

            alert(
                "Issue submitted successfully!\n\n" +
                "Warning: A similar issue already exists.\n" +
                "Similar Issue: " +
                result.duplicate_detection.similar_issue_title
            );

        } else {

            alert(
                "Your issue has been submitted successfully!\n" +
                "No duplicate issue found."
            );

        }

        issueForm.reset();

        loadDashboard();

    } catch (error) {

        console.error("Issue Submission Failed:", error);

        alert("Unable to submit issue. Please check whether the backend is running.");

    }

});


// 3. UPDATE ISSUE STATUS
async function updateIssueStatus(issueId, currentStatus) {

    const statusFlow = {
        "Pending": "In Progress",
        "In Progress": "Resolved",
        "Resolved": "Pending"
    };

    const newStatus = statusFlow[currentStatus] || "Pending";

    try {

        const response = await fetch(
            `/api/issues/${issueId}/status`,
            {
                method: "PUT",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    status: newStatus
                })
            }
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.message || "Status update failed");
        }

        alert("Issue status updated to: " + newStatus);

        loadDashboard();

    } catch (error) {

        console.error("Status Update Failed:", error);

        alert("Unable to update issue status.");

    }

}


// 4. LOAD STUDENT DASHBOARD
async function loadDashboard() {

    try {

        const response = await fetch("/api/issues");

        if (!response.ok) {
            throw new Error("Unable to load issues");
        }

        const issues = await response.json();

        // STUDENT DASHBOARD STATISTICS
        document.getElementById("totalIssues").textContent = issues.length;

        document.getElementById("pendingIssues").textContent =
            issues.filter(issue => issue.status === "Pending").length;

        document.getElementById("resolvedIssues").textContent =
            issues.filter(issue => issue.status === "Resolved").length;


        // HOMEPAGE STATISTICS
        document.getElementById("totalReported").textContent = issues.length;

        document.getElementById("totalResolved").textContent =
            issues.filter(issue => issue.status === "Resolved").length;

        document.getElementById("totalHighPriority").textContent =
            issues.filter(issue => issue.priority === "High").length;


        // LOAD ISSUES TABLE
        const tableBody = document.getElementById("issuesTableBody");

        tableBody.innerHTML = "";

        if (issues.length === 0) {

            tableBody.innerHTML =
                `<tr><td colspan="6">No issues reported yet.</td></tr>`;

        } else {

            issues.forEach(function(issue) {

                const row = document.createElement("tr");

                const values = [
                    issue.title,
                    issue.category,
                    issue.location,
                    issue.priority || "Not classified",
                    issue.status || "Pending"
                ];

                values.forEach(function(value) {

                    const cell = document.createElement("td");

                    cell.textContent = value || "Not available";

                    row.appendChild(cell);

                });

                // CREATE STATUS UPDATE BUTTON
                const actionCell = document.createElement("td");

                const button = document.createElement("button");

                button.textContent = "Update Status";

                button.addEventListener("click", function() {

                    updateIssueStatus(issue.id, issue.status);

                });

                actionCell.appendChild(button);

                row.appendChild(actionCell);

                tableBody.appendChild(row);

            });

        }

        // UPDATE ANALYTICS
        renderAnalytics(issues);

        console.log("Dashboard Updated Successfully:", issues);

    } catch (error) {

        console.error("Dashboard Loading Failed:", error);

        document.getElementById("issuesTableBody").innerHTML =
            `<tr><td colspan="6">Unable to load issues. Check backend connection.</td></tr>`;

    }

}


// ==========================================
// 5. ANALYTICS DASHBOARD
// ==========================================

let categoryChart;
let priorityChart;
let statusChart;

function renderAnalytics(issues) {

    if (typeof Chart === "undefined") {
        console.error("Chart.js could not be loaded.");
        return;
    }

    // CHART TEXT STYLE (matches the sage theme)
    Chart.defaults.color = "#5F6F63";
    Chart.defaults.font.family = "Arial, sans-serif";

    // COUNT ISSUES BY CATEGORY
    const categories = {};

    issues.forEach(issue => {
        const category = issue.category || "Other";
        categories[category] = (categories[category] || 0) + 1;
    });

    // COUNT ISSUES BY PRIORITY
    const priorities = {
        High: 0,
        Medium: 0,
        Low: 0
    };

    issues.forEach(issue => {
        const priority = issue.priority || "Low";

        if (priorities[priority] !== undefined) {
            priorities[priority]++;
        }
    });

    // COUNT ISSUES BY STATUS
    const statuses = {
        Pending: 0,
        "In Progress": 0,
        Resolved: 0
    };

    issues.forEach(issue => {
        const status = issue.status || "Pending";

        if (statuses[status] !== undefined) {
            statuses[status]++;
        }
    });

    // REMOVE OLD CHARTS BEFORE CREATING NEW ONES
    if (categoryChart) categoryChart.destroy();
    if (priorityChart) priorityChart.destroy();
    if (statusChart) statusChart.destroy();

    // CATEGORY CHART
    categoryChart = new Chart(
        document.getElementById("categoryChart"),
        {
            type: "bar",
            data: {
                labels: Object.keys(categories),
                datasets: [{
                    label: "Number of Issues",
                    data: Object.values(categories),
                    backgroundColor: "#6B8F71",
                    borderRadius: 6
                }]
            },
            options: {
                responsive: true
            }
        }
    );

    // PRIORITY CHART
    priorityChart = new Chart(
        document.getElementById("priorityChart"),
        {
            type: "pie",
            data: {
                labels: Object.keys(priorities),
                datasets: [{
                    data: Object.values(priorities),
                    backgroundColor: [
                        "#C8664F",
                        "#D9A441",
                        "#6B8F71"
                    ],
                    borderColor: "#FFFFFF",
                    borderWidth: 2
                }]
            },
            options: {
                responsive: true
            }
        }
    );

    // STATUS CHART
    statusChart = new Chart(
        document.getElementById("statusChart"),
        {
            type: "doughnut",
            data: {
                labels: Object.keys(statuses),
                datasets: [{
                    data: Object.values(statuses),
                    backgroundColor: [
                        "#D9A441",
                        "#7FA6A0",
                        "#54775B"
                    ],
                    borderColor: "#FFFFFF",
                    borderWidth: 2
                }]
            },
            options: {
                responsive: true
            }
        }
    );

}


// ==========================================
// CAMPUS KNOWLEDGE ASSISTANT
// ==========================================

async function askAssistant() {
    const questionInput = document.getElementById("assistantQuestion");
    const answerBox = document.getElementById("assistantAnswer");

    const question = questionInput.value.trim();

    if (!question) {
        answerBox.innerText = "Please enter a question first.";
        return;
    }

    answerBox.innerText = "Searching the campus knowledge base...";

    try {
        const response = await fetch("/api/assistant", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        const result = await response.json();

        if (result.success) {
            answerBox.innerText = result.answer;
        } else {
            answerBox.innerText = result.message || "Unable to find an answer.";
        }

    } catch (error) {
        console.error("Assistant Error:", error);
        answerBox.innerText = "Could not connect to the backend. Please check that the server is running.";
    }
}


// 6. START APPLICATION
checkBackendConnection();
loadDashboard();