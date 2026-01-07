document.addEventListener("DOMContentLoaded", async () => {
    
    // ... (fetching data remains the same) ...
    const response = await fetch("http://127.0.0.1:5000/analytics");
    const data = await response.json();

    // --- Doughnut Chart ---
    const ctxProd = document.getElementById('productivityChart');
    new Chart(ctxProd, {
        type: 'doughnut',
        data: {
            labels: ['Completed', 'Pending', 'Overdue'],
            datasets: [{
                data: data.doughnut, 
                backgroundColor: ['#00e676', '#ffb74d', '#ff1744'],
                borderWidth: 0
            }]
        },
        // 👇 FIX 1: Add maintainAspectRatio here
        options: {
            responsive: true,
            maintainAspectRatio: false, 
            plugins: {
                legend: { position: 'bottom' } // Optional: moves labels to bottom
            }
        }
    });

    // --- Line Chart (Consistency) ---
    const ctxLine = document.getElementById('lineChart');
    new Chart(ctxLine, {
        type: 'line',
        data: {
            labels: data.line_graph.labels,
            datasets: [{
                label: 'Tasks Completed',
                data: data.line_graph.data,
                borderColor: '#651fff',
                tension: 0.4,
                fill: true,
                backgroundColor: 'rgba(101, 31, 255, 0.1)'
            }]
        },
        // 👇 FIX 2: Add maintainAspectRatio here too
        options: { 
            responsive: true,
            maintainAspectRatio: false, 
            scales: { 
                y: { 
                    beginAtZero: true, 
                    ticks: { stepSize: 1 } 
                } 
            } 
        }
    });
});