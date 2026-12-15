  fetch("http://127.0.0.1:8000/fetch_journal",{method: "GET"})
  .then(response =>response.json()) // converts json to js body
  .then(data => {
    document.getElementById("entry").innerHTML = data;

    data.forEach(note=>{
    console.log(note[0]);
    console.log(note[1]);
    console.log(note[2]);
    console.log(note[3]);
  });

