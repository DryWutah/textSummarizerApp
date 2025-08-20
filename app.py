from flask import Flask, render_template, request
import textwrap
from transformers import pipeline

# Initialize the Flask application
app = Flask(__name__)

# Load the summarization model once when the app starts
# This is more efficient than loading it on every request
summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

def summarize_text(text):
    """
    Summarizes the given text using the pre-loaded pipeline.
    This is your original function, slightly adapted.
    """
    max_chunk_size = 1024

    # The pipeline handles tokenization, so we can check the number of tokens
    # A simple length check is also a good first pass
    if len(text.split()) > max_chunk_size:
        # Using textwrap to split the text into chunks
        chunks = textwrap.wrap(text, max_chunk_size, break_long_words=False, break_on_hyphens=False)
        summaries = []

        # Summarize each chunk individually
        for chunk in chunks:
            summary_result = summarizer(chunk, max_length=150, min_length=30, do_sample=False)
            summaries.append(summary_result[0]['summary_text'])
        
        # Join the summaries of the chunks
        return ' '.join(summaries)
    else:
        # If the text is short enough, summarize it in one go
        summary_result = summarizer(text, max_length=150, min_length=30, do_sample=False)
        return summary_result[0]['summary_text']

@app.route('/', methods=['GET', 'POST'])
def index():
    """
    Handles requests to the main page.
    GET: Displays the main page with the form.
    POST: Processes the form, summarizes the text, and displays the result.
    """
    summary = ""
    original_text = ""
    if request.method == 'POST':
        # Get the text from the form submitted by the user
        original_text = request.form['text_to_summarize']
        if original_text:
            # Call our function to get the summary
            summary = summarize_text(original_text)
            
    # Render the HTML page, passing the variables to it
    return render_template('index.html', original_text=original_text, summary=summary)

# This block runs the app when the script is executed
if __name__ == '__main__':
    # Setting debug=True allows you to see errors and automatically reloads the server on changes
    app.run(debug=True)