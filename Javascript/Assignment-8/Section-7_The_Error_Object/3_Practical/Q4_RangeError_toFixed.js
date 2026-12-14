// Question: 
try {
  let amount = 25.5;
  console.log(amount.toFixed(200));
} catch (error) {
  console.log("Error name   :", error.name);      // RangeError
  console.log("Error message:", error.message);   // toFixed() digits argument must be between 0 and 100
}
