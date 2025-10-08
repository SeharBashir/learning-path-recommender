async function getRecommendations() {
  const internId = document.getElementById('internId').value;
  const response = await fetch(`http://127.0.0.1:5000/recommend?intern_id=${internId}`);
  const data = await response.json();
  
  const resultList = document.getElementById('result');
  resultList.innerHTML = '';
  data.forEach(([module, score]) => {
    const li = document.createElement('li');
    li.textContent = `Module ${module} - Score: ${score.toFixed(2)}`;
    resultList.appendChild(li);
  });
}
