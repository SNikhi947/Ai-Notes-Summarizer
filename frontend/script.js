const API_URL = "http://localhost:8000";

// DOM Elements
const textInput = document.getElementById('text-input');
const fileInput = document.getElementById('file-input');
const summarizeBtn = document.getElementById('summarize-btn');
const outputContent = document.getElementById('output-content');
const loader = document.getElementById('loader');
const statusBadge = document.getElementById('status-badge');
const timeBadge = document.getElementById('time-badge');
const outputActions = document.getElementById('output-actions');
const themeToggle = document.getElementById('theme-toggle');

// Tabs
const tabs = document.querySelectorAll('.tab-btn');
let activeTab = 'text';

tabs.forEach(tab => {
    tab.addEventListener('click', () => {
        tabs.forEach(t => t.classList.remove('active'));
        document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
        
        tab.classList.add('active');
        document.getElementById(`${tab.dataset.tab}-tab`).classList.add('active');
        activeTab = tab.dataset.tab;
    });
});

// Drag & Drop
const dropZone = document.getElementById('drop-zone');
const fileInfo = document.getElementById('file-info');

dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('dragover');
});

dropZone.addEventListener('dragleave', () => dropZone.classList.remove('dragover'));

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('dragover');
    const files = e.dataTransfer.files;
    handleFiles(files);
});

fileInput.addEventListener('change', (e) => handleFiles(e.target.files));

let selectedFile = null;

function handleFiles(files) {
    if (files.length > 0) {
        selectedFile = files[0];
        fileInfo.textContent = `Selected: ${selectedFile.name}`;
        fileInfo.classList.remove('hidden');
    }
}

// Dark Mode
themeToggle.addEventListener('click', () => {
    const body = document.body;
    const currentTheme = body.getAttribute('data-theme');
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    body.setAttribute('data-theme', newTheme);
    feather.replace();
});

// Summarize Action
summarizeBtn.addEventListener('click', async () => {
    const length = document.getElementById('length-selector').value;
    const format = document.getElementById('format-selector').value;
    
    // Validation
    if (activeTab === 'text' && !textInput.value.trim()) {
        alert("Please enter some text.");
        return;
    }
    if (activeTab === 'file' && !selectedFile) {
        alert("Please select a file.");
        return;
    }

    // UI Updates
    loader.classList.remove('hidden');
    statusBadge.textContent = "Processing...";
    statusBadge.style.color = "var(--primary)";
    outputActions.classList.add('hidden');
    outputContent.innerHTML = "";

    const formData = new FormData();
    formData.append('length', length);
    formData.append('format_type', format);

    if (activeTab === 'text') {
        formData.append('text', textInput.value);
    } else {
        formData.append('file', selectedFile);
    }

    try {
        const response = await fetch(`${API_URL}/summarize`, {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.error) throw new Error(data.error);

        // Render Result
        let formattedSummary = data.summary;
        if(format === 'bullets') {
            // Convert newline bullets to HTML list
            formattedSummary = "<ul>" + data.summary.split('\n').map(line => `<li>${line.replace('•', '')}</li>`).join('') + "</ul>";
        }

        outputContent.innerHTML = formattedSummary;
        timeBadge.textContent = `${data.processing_time}s`;
        timeBadge.classList.remove('hidden');
        statusBadge.textContent = "Completed";
        statusBadge.style.color = "green";
        outputActions.classList.remove('hidden');

    } catch (error) {
        outputContent.innerHTML = `<p style="color:red">Error: ${error.message}</p>`;
        statusBadge.textContent = "Failed";
        statusBadge.style.color = "red";
    } finally {
        loader.classList.add('hidden');
    }
});

// Download PDF
document.getElementById('download-pdf').addEventListener('click', async () => {
    const text = outputContent.innerText;
    if(!text) return;
    
    const formData = new FormData();
    formData.append('summary', text);
    formData.append('format', 'pdf');

    const response = await fetch(`${API_URL}/export`, { method: 'POST', body: formData });
    const blob = await response.blob();
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = "Summary.pdf";
    document.body.appendChild(a);
    a.click();
    a.remove();
});