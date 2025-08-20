// Create a context menu item
chrome.contextMenus.create({
    id: "analyze-job-description",
    title: "Analyze Job Description",
    contexts: ["selection"]
});

// Listen for clicks on the context menu item
chrome.contextMenus.onClicked.addListener((info, tab) => {
    if (info.menuItemId === "analyze-job-description") {
        // Send a message to the content script in the active tab
        chrome.tabs.sendMessage(tab.id, {
            command: "analyze",
            selectedText: info.selectionText
        });
    }
});
