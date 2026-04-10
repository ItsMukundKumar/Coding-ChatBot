<!-- Project Title -->
<h1 align="center">💬 Coding Chatbot (Gemini + Streamlit)</h1>

<!-- Subtitle -->
<p align="center">
  A simple AI-powered coding assistant built using Google Gemini and Streamlit.
</p>

<hr>

<!-- Author -->
<p align="center">
  <b>Created by Mukund Kumar</b>
</p>

<hr>

<!-- Overview -->
<h2>📌 Overview</h2>
<p>
This project is a chatbot application that helps users solve coding-related queries.
It uses the Gemini API for generating responses and Streamlit for building the UI.
</p>

<!-- Features -->
<h2>🚀 Features</h2>
<ul>
  <li>Interactive chat interface</li>
  <li>Powered by Gemini AI (gemini-2.5-flash)</li>
  <li>Maintains conversation history</li>
  <li>Clean and minimal UI</li>
  <li>Secure API key handling (.env / Streamlit secrets)</li>
</ul>

<!-- Tech Stack -->
<h2>🛠️ Tech Stack</h2>
<ul>
  <li>Python</li>
  <li>Streamlit</li>
  <li>Google Gemini API</li>
  <li>python-dotenv</li>
</ul>

<!-- Project Structure -->
<h2>📂 Project Structure</h2>
<pre>
project/
│── app.py
│── requirements.txt
│── .env (not included in repo)
│── .gitignore
</pre>

<!-- Installation -->
<h2>⚙️ Installation</h2>

<h3>1. Clone the repository</h3>
<pre>
git clone https://github.com/ItsMukundKumar/Coding-ChatBot.git
cd Coding ChatBot
</pre>

<h3>2. Create virtual environment</h3>
<pre>
python -m venv venv
venv\Scripts\activate   (Windows)
</pre>

<h3>3. Install dependencies</h3>
<pre>
pip install -r requirements.txt
</pre>

<h3>4. Add API Key</h3>
<p>Create a <code>.env</code> file and add:</p>
<pre>
GEMINI_API_KEY=your_api_key_here
</pre>

<h3>5. Run the app</h3>
<pre>
streamlit run app.py
</pre>

<!-- Deployment -->
<h2>🌐 Deployment</h2>
<p>
You can deploy this app easily using Streamlit Cloud:
</p>
<ol>
  <li>Push your code to GitHub</li>
  <li>Go to Streamlit Cloud</li>
  <li>Connect your repository</li>
  <li>Add <code>GEMINI_API_KEY</code> in Secrets</li>
</ol>

<!-- Screenshot (Optional) -->
<h2>📸 Screenshot</h2>
<p>Add your app screenshot here</p>

<!-- Future Improvements -->
<h2>📈 Future Improvements</h2>
<ul>
  <li>Streaming responses (typing effect)</li>
  <li>Code syntax highlighting</li>
  <li>Multi-language support</li>
  <li>User authentication</li>
</ul>

<!-- License -->
<h2>📄 License</h2>
<p>
This project is open-source and available under the MIT License.
</p>

<hr>

<!-- Footer -->
<p align="center">
  Made with ❤️ using Streamlit & Gemini
</p>