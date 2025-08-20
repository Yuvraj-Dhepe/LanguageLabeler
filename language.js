// Listen for messages from the background script
chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
    if (message.command === "analyze") {
        const selectedText = message.selectedText;

        // Send the selected text to the backend
        fetch('http://localhost:5000/analyze', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text: selectedText }),
        })
        .then(response => response.json())
        .then(data => {
            // For now, just log the data to the console.
            // In a future step, we could display this in a more user-friendly way.
            console.log('Analysis result:', data);
            alert('Languages found: ' + data.languages.join(', '));
            sendResponse({status: "success"});
        })
        .catch((error) => {
            console.error('Error:', error);
            alert('Error analyzing text. Make sure the backend server is running.');
            sendResponse({status: "error"});
        });
        // Return true to indicate that the response will be sent asynchronously
        return true;
    }
});
