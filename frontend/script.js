
// PASTE YOUR CURRENT NGROK PUBLIC URL HERE
const apiUrl = "YOUR_NGROK_URL/generate_post"; 

// Get references to all the HTML elements
const topicEl = document.getElementById('topic');
const toneGroupEl = document.getElementById('tone');
const audienceEl = document.getElementById('audience');
const lengthEl = document.getElementById('length');
const generateBtn = document.getElementById('generate-btn');
const resultEl = document.getElementById('result');

// Handle tone button clicks
toneGroupEl.addEventListener('click', (e) => {
  if (e.target.tagName === 'BUTTON') {
    for (const child of toneGroupEl.children) {
      child.classList.remove('active');
    }
    e.target.classList.add('active');
  }
});

// Main function when the generate button is clicked
// Notice the 'async' keyword right here. This is the fix.
generateBtn.addEventListener('click', async () => {
  // 1. Get all the user's inputs
  const topic = topicEl.value;
  const activeToneButton = toneGroupEl.querySelector('.active');
  const tone = activeToneButton.textContent;
  const audience = audienceEl.value;
  const length = lengthEl.value;

  if (!topic) {
    alert("Please enter a topic!");
    return;
  }

  // 2. Show a loading message
  resultEl.innerHTML = "";
  resultEl.classList.add('loading');
  
  // This is the new, more patient try/catch block
  try {
    // 1. Create a controller that lets us set a timeout
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 180000); // 180,000 ms = 3 minutes

    // 2. Prepare the data to send to the backend
    const requestData = {
      topic: topic,
      tone: tone,
      length: length,
      audience: audience,
      samples: 1
    };

    // 3. Make the API call, now with the timeout signal included
    const response = await fetch(apiUrl, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(requestData),
      signal: controller.signal // This tells fetch to obey our timeout
    });

    // 4. Clear the timeout timer since we got a response
    clearTimeout(timeoutId);

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }


    // 5. Display the result
    const data = await response.json();

// 5. Display the result (support multiple posts)
resultEl.textContent = "";
resultEl.classList.remove('loading');

// If backend sends multiple posts in a single string
resultEl.innerHTML = data.post
  .split(/\n\n+/)
  .map((p, i) => `<p><b>Post ${i+1}:</b><br>${p}</p>`)
  .join("<hr>");


  } catch (error) {
    // 6. Show an error message if something goes wrong
    resultEl.classList.remove('loading');
    if (error.name === 'AbortError') {
       resultEl.textContent = "The request timed out. The AI model is taking a very long time to respond. Please try again in a moment.";
    } else {
       resultEl.textContent = `An error occurred: ${error.message}. Please check the Colab notebook and make sure the server is still running.`;
    }
    console.error("Fetch error:", error);
  }
});