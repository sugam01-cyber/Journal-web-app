fetch("http://127.0.0.1:8000/fetch_journal")
    .then(res => res.json())
    .then(data => {
        document.getElementById("entry").innerHTML = data.map(note => {

            let date = new Date(note[3]);

            let formattedDate = date.toLocaleString("en-US", {
                year: "numeric",
                month: "long",
                day: "numeric",
                hour: "2-digit",
                minute: "2-digit"
            });

            return `
                <div class="new_entry">
                    <h2 class="entry-title">${note[1]}</h2>
                    <p class="entry-date">${formattedDate}</p>
                    <p class="entry-content">${note[2]}</p>
                </div>
            `
        }).join("");
    });
