fetch("http://127.0.0.1:8000/fetch_journal")
    .then(res => res.json())
    .then(data => {
        document.getElementById("entry").innerHTML = data.map(note => {

            // Format the date
            let date = new Date(note[3]);

            let formattedDate = date.toLocaleString("en-US", {
                year: "numeric",
                month: "long",
                day: "numeric",
                hour: "2-digit",
                minute: "2-digit"
            });

            return `
                <div>
                    <h2>${note[1]}</h2>
                    <p>${formattedDate}</p>
                    <p>${note[2]}</p>
                </div>
            `;
        }).join("");
    });