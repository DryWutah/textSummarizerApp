// Get the form, button, and loader elements from the HTML
const form = document.getElementById('summarize-form');
const button = document.getElementById('summarize-button');
const loader = document.getElementById('loader');

// Add an event listener that triggers when the form is submitted
form.addEventListener('submit', function() {
    // Disable the button to prevent multiple clicks
    button.disabled = true;
    button.innerText = 'Working...';
    
    // Show the loader by changing its display style
    loader.style.display = 'flex';
});