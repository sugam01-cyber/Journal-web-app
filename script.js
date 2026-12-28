function fetching_data_and_showing(){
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
}
let modal=document.getElementById("emptyEntryModal");


function remove_popup(){  
    modal.classList.remove("is-open") //this needs a onclick trigger 
}


function save_entry(){
    let title=document.getElementById("title").value;
    let content=document.getElementById("body").value;
    
    let button=document.getElementById("keepWritingBtn"); //gets button element
    button.addEventListener("click",remove_popup); //removing () cuz it'll make js immediately execute function without waiting button to be clicked
    if(title.trim()===""||content.trim()===""){  //frontend input validation
       // alert("Fields cannot be Empty! ");
       modal.classList.add("is-open");

        return;
    }

    fetch("http://127.0.0.1:8000/add_journal",{method:"POST",
        headers:{"Content-Type":"application/json"},
        body: JSON.stringify({
            title:title,
            content:content
            
        })

    })
    .then(response=>response.json())
    .then(data=>{
        console.log(data);
        fetching_data_and_showing();
});
} 
function registration(){
    const username=document.getElementById("body").value;
    const email=document.getElementById("email").value;
    const password=document.getElementById("password").value;
    
    if (username.trim()===""||email.trim()===""||password.trim()===""){
        alert ("fields cannot be empty ..."); //later handle more gracefully
        return;
    }
    fetch("http://127.0.0.1:8000/registration",{method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({
            email:email,
            password:password,
            username:username
        })

    })


}

function login(){
    const loginusername=document.getElementById("login-username").value;
    const loginemail=document.getElementById("login-email").value;
    const loginpassword=document.getElementById("login-password").value;

    if (loginusername.trim()===""||loginemail.trim()===""||loginpassword.trim()===""){
        alert ("fields cannot be empty..."); //gonna handle more gracefully 
        return;
    }

    fetch("http://127.0.0.1:8000/login",{method:"POST",
        headers:{"Content-Type":"application/json"},
        logindatas:JSON.stringify({
            email:loginemail,
            username:loginusername,
            password:loginpassword
        })
    })

}


fetching_data_and_showing();



