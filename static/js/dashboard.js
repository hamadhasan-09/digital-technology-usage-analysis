let platformChart;
let deviceChart;

async function loadDashboard() {
    try {
        const responses = await Promise.all([
            fetch("/api/summary"),
            fetch("/api/students")
        ]);

        if (!responses[0].ok || !responses[1].ok) {
            throw new Error("The server could not load the Access database records.");
        }

        const summary = await responses[0].json();
        const students = await responses[1].json();

        document.getElementById("totalRecords").textContent = summary.total_records;
        document.getElementById("averageScreenTime").textContent =
            String(summary.average_screen_time) + " h";
        document.getElementById("averageInternetUsage").textContent =
            String(summary.average_internet_usage) + " GB";
        document.getElementById("tableRecordCount").textContent =
            String(students.length) + " records";

        showStudents(students);
        showCharts(summary);
    } catch (error) {
        document.getElementById("studentsTableBody").innerHTML =
            '<tr><td colspan="5" class="loading-cell">' +
            escapeHtml(error.message) + '</td></tr>';
        document.getElementById("tableRecordCount").textContent = "Database unavailable";
    }
}

function showStudents(students) {
    const body = document.getElementById("studentsTableBody");
    if (students.length === 0) {
        body.innerHTML = '<tr><td colspan="5" class="loading-cell">No records found.</td></tr>';
        return;
    }

    body.innerHTML = students.map(function (student) {
        return '<tr>' +
            '<td>' + escapeHtml(student.student_id) + '</td>' +
            '<td>' + escapeHtml(student.device_type) + '</td>' +
            '<td>' + Number(student.screen_time).toFixed(1) + ' hours</td>' +
            '<td>' + escapeHtml(student.platform) + '</td>' +
            '<td>' + Number(student.internet_usage).toFixed(1) + ' GB</td>' +
            '</tr>';
    }).join("");
}

function showCharts(summary) {
    const platformLabels = Object.keys(summary.platform_distribution);
    const platformValues = Object.values(summary.platform_distribution);
    const deviceLabels = Object.keys(summary.device_distribution);
    const deviceValues = Object.values(summary.device_distribution);

    if (platformChart) platformChart.destroy();
    if (deviceChart) deviceChart.destroy();

    platformChart = new Chart(document.getElementById("platformChart"), {
        type: "bar",
        data: {
            labels: platformLabels,
            datasets: [{
                label: "Number of students",
                data: platformValues,
                backgroundColor: "#5275f5",
                borderRadius: 7,
                maxBarThickness: 42
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                x: { grid: { display: false } },
                y: { beginAtZero: true, ticks: { precision: 0 }, grid: { color: "#edf1f7" } }
            }
        }
    });

    deviceChart = new Chart(document.getElementById("deviceChart"), {
        type: "doughnut",
        data: {
            labels: deviceLabels,
            datasets: [{
                data: deviceValues,
                backgroundColor: ["#5275f5", "#28b7a5", "#f0b44d"],
                borderWidth: 3,
                borderColor: "#ffffff"
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: "62%",
            plugins: { legend: { position: "bottom", labels: { usePointStyle: true, padding: 18 } } }
        }
    });
}

function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, function (character) {
        return {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#039;"
        }[character];
    });
}

document.addEventListener("DOMContentLoaded", loadDashboard);
