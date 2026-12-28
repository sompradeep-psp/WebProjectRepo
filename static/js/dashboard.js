async function loadTasks() {

    const table = document.getElementById("taskTable");

    try {

        const response = await fetch("/api/tasks/my-tasks/");

        if (!response.ok) {
            throw new Error("Failed to retrieve tasks");
        }

        const tasks = await response.json();

        table.replaceChildren();

        tasks.forEach(task => {

            const row = document.createElement("tr");

            const values = [
                task.title,
                task.project_name,
                task.status,
                task.priority,
                task.due_date || "Not assigned"
            ];

            values.forEach(value => {

                const cell = document.createElement("td");

                cell.textContent = value;

                row.appendChild(cell);
            });

            table.appendChild(row);
        });

    } catch (error) {

        document.getElementById("message").textContent =
            "Unable to load assigned tasks.";
    }
}

loadTasks();