document.getElementById("employeeForm").addEventListener("submit", async function(e){

    e.preventDefault();

    const data = {
        fullname: document.getElementById("fullname").value,
        department: document.getElementById("department").value,
        salary: document.getElementById("salary").value
    };

    const response = await fetch("http://127.0.0.1:5000/add_employee", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify(data)
    });

    const result = await response.json();

    document.getElementById("message").innerText = result.message;

});