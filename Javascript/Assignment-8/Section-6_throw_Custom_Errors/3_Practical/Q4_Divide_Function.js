// Question: 
function divide(a, b) {
  if (b === 0) {
    throw "Cannot divide by zero";
  }
  return a / b;
}

try {
  console.log(divide(10, 2));   // 5
  console.log(divide(10, 0));   // throws
} catch (error) {
  console.log("Error:", error); // Error: Cannot divide by zero
}
