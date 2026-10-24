body {
  margin: 0;
  font-family: Arial, sans-serif;
  background: linear-gradient(135deg, #eef6ff, #f5f7fb);
  color: #1d2a39;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 24px;
}

.hero {
  text-align: center;
  margin-bottom: 24px;
}

.hero h1 {
  font-size: 2.5rem;
  margin-bottom: 8px;
}

.hero p {
  font-size: 1.05rem;
  color: #4d5d6f;
}

.layout {
  display: grid;
  grid-template-columns: 1.1fr 1fr;
  gap: 24px;
}

.card {
  background: #fff;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 10px 30px rgba(16, 24, 40, 0.08);
}

form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

label {
  display: flex;
  flex-direction: column;
  font-weight: 600;
  color: #334155;
  gap: 8px;
}

input, select, button {
  border-radius: 10px;
  border: 1px solid #dfe7f1;
  padding: 12px 14px;
  font-size: 1rem;
}

input:focus, select:focus {
  outline: 2px solid #7db7ff;
  border-color: transparent;
}

.grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 16px;
}

.checkbox {
  flex-direction: row !important;
  align-items: center;
  gap: 10px;
}

.checkbox input {
  width: 18px;
  height: 18px;
}

button {
  background: #0f766e;
  color: white;
  font-weight: 700;
  cursor: pointer;
  transition: 0.2s ease;
}

button:hover {
  background: #115e59;
}

.placeholder {
  color: #64748b;
  font-style: italic;
}

.result-section {
  margin-top: 18px;
}

.result-section h3 {
  margin-bottom: 10px;
}

.result-section ul {
  margin: 0;
  padding-left: 20px;
}

.result-section li {
  margin-bottom: 8px;
  line-height: 1.5;
}

@media (max-width: 800px) {
  .layout {
    grid-template-columns: 1fr;
  }

  .grid {
    grid-template-columns: 1fr;
  }
}
