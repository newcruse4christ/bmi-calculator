const form = document.getElementById('bmi-form');
const result = document.getElementById('result');

form.addEventListener('submit', async (event) => {
  event.preventDefault();

  const weight = Number(document.getElementById('weight').value);
  const height = Number(document.getElementById('height').value);

  try {
    const response = await fetch('/api/bmi', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ weight_kg: weight, height_cm: height })
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || 'Invalid input');
    }

    result.classList.remove('hidden');
    result.innerHTML = `BMI: <strong>${data.bmi}</strong> — <span>${data.category}</span>`;
  } catch (error) {
    result.classList.remove('hidden');
    result.style.background = '#fef2f2';
    result.style.color = '#dc2626';
    result.style.borderColor = '#fecaca';
    result.textContent = error.message;
  }
});
