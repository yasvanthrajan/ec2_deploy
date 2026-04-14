const API = "http://127.0.0.1:5000";

// Add Note
function addNote() {
    const title = document.getElementById("title").value;
    const content = document.getElementById("content").value;

    fetch(`${API}/add-note`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ title, content })
    })
    .then(res => res.json())
    .then(() => {
        getNotes();
    });
}

// Get Notes
function getNotes() {
    fetch(`${API}/notes`)
    .then(res => res.json())
    .then(data => {
        const container = document.getElementById("notesContainer");
        container.innerHTML = "";

        data.forEach(note => {
            container.innerHTML += `
                <div class="note">
                    <h3>${note.title}</h3>
                    <p>${note.content}</p>
                    <button onclick="deleteNote('${note._id}')">Delete</button>
                </div>
            `;
        });
    });
}

// Delete Note
function deleteNote(id) {
    fetch(`${API}/delete-note/${id}`, {
        method: "DELETE"
    })
    .then(() => getNotes());
}

// Load notes on start
getNotes();