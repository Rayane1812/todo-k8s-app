const API_URL = "http://localhost:5000";

async function loadTasks() {
  const list = document.getElementById("task-list");
  try {
    const res = await fetch(`${API_URL}/tasks`);
    const tasks = await res.json();
    list.innerHTML = "";
    if (tasks.length === 0) {
      list.innerHTML = '<li class="empty">Aucune tâche pour le moment.</li>';
      return;
    }
    tasks.forEach(task => {
      const li = document.createElement("li");
      li.textContent = task.title;
      list.appendChild(li);
    });
  } catch (err) {
    list.innerHTML = '<li class="empty">Impossible de joindre le backend.</li>';
  }
}

async function addTask() {
  const input = document.getElementById("task-input");
  const title = input.value.trim();
  if (!title) return;

  await fetch(`${API_URL}/tasks`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title })
  });

  input.value = "";
  loadTasks();
}

document.getElementById("task-input").addEventListener("keydown", e => {
  if (e.key === "Enter") addTask();
});

loadTasks();
