// Simple SPA logic for the Todo frontend
const API_BASE = "http://localhost:8000";

const elements = {
  form: document.getElementById("task-form"),
  title: document.getElementById("title"),
  description: document.getElementById("description"),
  formError: document.getElementById("form-error"),
  taskList: document.getElementById("task-list"),
  noTasks: document.getElementById("no-tasks"),
  refreshBtn: document.getElementById("refresh-btn"),
};

async function fetchTasks() {
  try {
    const res = await fetch(`${API_BASE}/tasks`);
    if (!res.ok) {
      throw new Error("Failed to fetch tasks");
    }
    const tasks = await res.json();
    renderTasks(tasks);
  } catch (err) {
    console.error(err);
    elements.taskList.innerHTML = "";
    elements.noTasks.hidden = false;
    elements.noTasks.textContent = "Unable to load tasks. Please try again.";
  }
}

function renderTasks(tasks) {
  elements.taskList.innerHTML = "";
  if (!tasks.length) {
    elements.noTasks.hidden = false;
    elements.noTasks.textContent = "No pending tasks yet. Add one above!";
    return;
  }

  elements.noTasks.hidden = true;

  tasks.forEach((task) => {
    const card = document.createElement("article");
    card.className = "task-card";

    const main = document.createElement("div");
    main.className = "task-main";

    const titleEl = document.createElement("h3");
    titleEl.className = "task-title";
    titleEl.textContent = task.title;
    main.appendChild(titleEl);

    if (task.description) {
      const descEl = document.createElement("p");
      descEl.className = "task-description";
      descEl.textContent = task.description;
      main.appendChild(descEl);
    }

    const meta = document.createElement("div");
    meta.className = "task-meta";
    const createdDate = new Date(task.created_at);
    meta.textContent = `Created at ${createdDate.toLocaleString()}`;
    main.appendChild(meta);

    const actions = document.createElement("div");
    actions.className = "task-actions";

    const pill = document.createElement("span");
    pill.className = "task-pill";
    pill.textContent = "Pending";
    actions.appendChild(pill);

    const doneBtn = document.createElement("button");
    doneBtn.type = "button";
    doneBtn.className = "btn primary small";
    doneBtn.textContent = "Done";
    doneBtn.addEventListener("click", () => handleComplete(task.id, doneBtn));
    actions.appendChild(doneBtn);

    card.appendChild(main);
    card.appendChild(actions);
    elements.taskList.appendChild(card);
  });
}

async function handleComplete(taskId, button) {
  try {
    button.disabled = true;
    const res = await fetch(`${API_BASE}/tasks/${taskId}/complete`, {
      method: "POST",
    });
    if (!res.ok) {
      throw new Error("Failed to complete task");
    }
    await fetchTasks();
  } catch (err) {
    console.error(err);
    button.disabled = false;
    alert("Unable to mark task as done. Please try again.");
  }
}

elements.form.addEventListener("submit", async (event) => {
  event.preventDefault();
  elements.formError.hidden = true;
  const title = elements.title.value.trim();
  const description = elements.description.value.trim();

  if (!title) {
    elements.formError.textContent = "Title is required.";
    elements.formError.hidden = false;
    return;
  }

  const payload = { title, description };

  try {
    const res = await fetch(`${API_BASE}/tasks`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(payload),
    });

    if (!res.ok) {
      const errorData = await res.json().catch(() => null);
      const msg = (errorData && errorData.detail) || "Failed to create task.";
      throw new Error(msg);
    }

    elements.title.value = "";
    elements.description.value = "";
    await fetchTasks();
  } catch (err) {
    console.error(err);
    elements.formError.textContent = err.message || "Failed to create task.";
    elements.formError.hidden = false;
  }
});

elements.refreshBtn.addEventListener("click", () => {
  fetchTasks();
});

// Initial load
fetchTasks();
