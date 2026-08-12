const form = document.getElementById("task-form");
const input = document.getElementById("task-input");
const taskList = document.getElementById("task-list");


form.addEventListener("submit", async function(event) {
    event.preventDefault();
    const title = input.value;
    if (title === "") {
        return;
    }

    const response = await fetch("http://127.0.0.1:8000/tasks", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            title: title
        })
    });

    const newTask = await response.json();
    console.log(newTask);
    input.value = "";    
    loadTasks();
});

function displayTasks(tasks) {
    taskList.innerHTML = "";
    tasks.forEach(function(task) {
        const li = document.createElement("li");
        li.textContent = task.title;
        const completeButton = document.createElement("button");
        completeButton.textContent = task.completed
    ? "Completed"
    : "Complete";
        completeButton.addEventListener("click", async function() {

            await fetch(`http://127.0.0.1:8000/tasks/${task.id}`, {
                method: "PUT",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    title: task.title,
                    completed: true
                })
            });
            loadTasks();
        });

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.addEventListener("click", async function() {
            await fetch(`http://127.0.0.1:8000/tasks/${task.id}`, {
                method: "DELETE"
            });
            loadTasks();
        });
        li.appendChild(completeButton);
        li.appendChild(deleteButton);
        taskList.appendChild(li);
    });
}

async function loadTasks() {
    const response = await fetch("http://127.0.0.1:8000/tasks");
    const tasks = await response.json();
    displayTasks(tasks);
}

loadTasks();