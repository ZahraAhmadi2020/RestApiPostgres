async function sendMessage() {
    /**
     * Sends a message to the API and clears input fields on success.
     * Validates inputs and handles errors.
     */
    const senderSelect = document.getElementById('sender');
    const titleInput = document.getElementById('title');
    const messageInput = document.getElementById('message');
    const sender = senderSelect.value;
    const title = titleInput.value.trim();
    const messageText = messageInput.value.trim();

    if (!title) {
        alert('Please enter a message title.');
        titleInput.focus();
        return;
    }
    if (!messageText) {
        alert('Please enter a message.');
        messageInput.focus();
        return;
    }

    const payload = { text: messageText };
    const requestData = { title, payload, sender };
    console.log('Sending:', requestData);

    try {
        const response = await fetch('http://localhost:8000/records', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(requestData)
        });

        if (!response.ok) {
            let errorDetail = 'Unknown error';
            try {
                const error = await response.json();
                errorDetail = error.detail || error.message || 'Server error';
            } catch {
                errorDetail = `HTTP ${response.status}: ${response.statusText}`;
            }
            throw new Error(errorDetail);
        }

        // Clear inputs
        titleInput.value = '';
        messageInput.value = '';
        alert('Message sent successfully!');
        await loadMessages();
    } catch (e) {
        console.error('Send error:', e);
        if (e.name === 'TypeError' && e.message.includes('fetch')) {
            alert('Cannot connect to server. Ensure API is running at http://localhost:8000/health');
        } else {
            alert(`Error sending message: ${e.message}`);
        }
    }
}

async function loadMessages() {
    /**
     * Loads all messages from the API and displays them as chat bubbles.
     */
    try {
        const response = await fetch('http://localhost:8000/records');
        if (!response.ok) {
            throw new Error(`Failed to fetch messages: HTTP ${response.status}`);
        }
        const messages = await response.json();
        const messagesDiv = document.getElementById('messages');
        messagesDiv.innerHTML = '';

        messages.forEach(msg => {
            const msgDiv = document.createElement('div');
            msgDiv.className = `message ${msg.sender.toLowerCase()}`;
            const payloadText = msg.payload.text || JSON.stringify(msg.payload);
            const time = new Date(msg.created_at).toLocaleTimeString();
            msgDiv.innerHTML = `
                <div class="message-bubble">
                    <div class="message-title">${msg.title} <small>(${msg.sender})</small></div>
                    <div class="message-text">${payloadText}</div>
                    <div class="message-time">${time}</div>
                </div>
            `;
            messagesDiv.appendChild(msgDiv);
        });

        // Auto-scroll to bottom
        messagesDiv.scrollTop = messagesDiv.scrollHeight;
    } catch (e) {
        console.error('Load error:', e);
        const messagesDiv = document.getElementById('messages');
        messagesDiv.innerHTML = '<div class="message">Error loading messages. Check console (F12).</div>';
        if (e.name === 'TypeError' && e.message.includes('fetch')) {
            alert('Cannot load messages: API not reachable. Check http://localhost:8000/health');
        }
    }
}

// Load messages on page load
window.onload = function() {
    console.log('Page loaded, starting loadMessages...');
    loadMessages();
};