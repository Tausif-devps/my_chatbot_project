document.addEventListener('DOMContentLoaded', function(){
  const startBtn = document.getElementById('startBtn');
  const nameInput = document.getElementById('name');
  const emailInput = document.getElementById('email');
  const signupMsg = document.getElementById('signup-msg');
  const signupSection = document.getElementById('signup');
  const chatSection = document.getElementById('chat');
  const chatBox = document.getElementById('chat-box');
  const chatForm = document.getElementById('chat-form');
  const userInput = document.getElementById('user-input');

  startBtn.addEventListener('click', function(){
    const name = nameInput.value.trim();
    const email = emailInput.value.trim();
    if(!name || !email){ signupMsg.textContent = 'Please enter name and email.'; return; }
    signupMsg.textContent = '';
    localStorage.setItem('chat_name', name);
    localStorage.setItem('chat_email', email);
    signupSection.classList.add('hidden');
    chatSection.classList.remove('hidden');
    addBotMessage('Hello ' + name + '! Ask me about admissions, courses or fees.');
  });

  chatForm.addEventListener('submit', async function(e){
    e.preventDefault();
    const text = userInput.value.trim();
    if(!text) return;
    addUserMessage(text);
    userInput.value = '';
    try{
      const resp = await fetch('/get', {
        method:'POST',
        headers: {'Content-Type':'application/x-www-form-urlencoded'},
        body: 'msg=' + encodeURIComponent(text) + '&email=' + encodeURIComponent(localStorage.getItem('chat_email') || '')
      });
      const data = await resp.json();
      addBotMessage(data.response);
    }catch(err){
      addBotMessage('Server error. Please try again later.');
      console.error(err);
    }
  });

  function addUserMessage(text){
    const d = document.createElement('div');
    d.className = 'msg user';
    d.textContent = text;
    chatBox.appendChild(d);
    chatBox.scrollTop = chatBox.scrollHeight;
  }
  function addBotMessage(text){
    const d = document.createElement('div');
    d.className = 'msg bot';
    d.textContent = text;
    chatBox.appendChild(d);
    chatBox.scrollTop = chatBox.scrollHeight;
  }
});
