tableau.extensions.initializeAsync().then(function() {
    console.log("Extension Initialized!");
    const myButton = document.getElementById("readDataBtn");
    myButton.addEventListener("click", getTableauData);
});

function getTableauData() {
    const dashboard = tableau.extensions.dashboardContent.dashboard;
    const firstChart = dashboard.worksheets[0];
    
    document.getElementById("resultText").innerText = "Analyzing data with AI... Please wait.";

    firstChart.getSummaryDataAsync().then(function (dataTable) {
        
        // 1. Extract the raw data into a readable format for ChatGPT
        let extractedData = [];
        
        // Loop through every row in the Tableau chart
        dataTable.data.forEach(function(row) {
            let rowData = {};
            // Loop through every column in that row
            row.forEach(function(cell, index) {
                let columnName = dataTable.columns[index].fieldName;
                rowData[columnName] = cell.value;
            });
            extractedData.push(rowData);
        });

        console.log("Data extracted: ", extractedData);

        // 2. Send this extracted data to our Python Server!
        fetch("http://localhost:5000/generate-insight", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ data: extractedData })
        })
        .then(response => response.json())
        .then(aiResponse => {
            // 3. Receive the AI Insight and print it on the screen!
            document.getElementById("resultText").innerText = aiResponse.insight;
        })
        .catch(error => {
            console.error("Error communicating with Python server:", error);
            document.getElementById("resultText").innerText = "Error: Could not reach the Python server.";
        });
    });
}