
try {
  displayResult();               // function not created yet
} catch (error) {
  console.log("Before fix ->", error.name + ": " + error.message);
}

// FIXED VERSION - create the function first, then call it:
function displayResult() {
  console.log("Result: Pass");
}
displayResult();
