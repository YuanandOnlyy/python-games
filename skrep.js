function calculate() {
    let num1 = parseFloat(document.getElementById("first").value);
    let num2 = parseFloat(document.getElementById("second").value);
    let result;

    // Check which operation is selected
    if (document.getElementById("add").checked) {
        result = num1 + num2;
        alert("The sum is " + result);
    } 
    else if (document.getElementById("sub").checked) {
        result = num1 - num2;
        alert("The difference is " + result);
    } 
    else if (document.getElementById("multi").checked) {
        result = num1 * num2;
        alert("The product is " + result);
    } 
    else if (document.getElementById("div").checked) {
        if (num2 === 0) {
            alert("Invalid number: Division by zero");
        } else {
            result = num1 / num2;
            alert("The quotient is " + result);
        }
    } else {
        // Alert if no operation is selected
        alert("Please select an operation.");
    }
    reset();
}

function reset() {
    document.getElementById("first").value = "";
    document.getElementById("second").value = "";
    document.getElementById("add").checked = false;
    document.getElementById("sub").checked = false;
    document.getElementById("multi").checked = false;
    document.getElementById("div").checked = false;
}

function display() {
    var xmlhttp = new XMLHttpRequest();
    xmlhttp.onreadystatechange = function() {
        if (this.readyState == 4 && this.status == 200) {
            document.getElementById("output").innerHTML = this.responseText;
        }
    }
    xmlhttp.open("GET", "parang.txt", true);
    xmlhttp.send();
}