// Question: 
try {
  console.log(marksTotal);
} catch (error) {
  console.log("Block 1 ->", error.name, "|", error.message);
  // ReferenceError | marksTotal is not defined
}
try {
  let marks = 90;
  marks();                      // a number is not a function
} catch (error) {
  console.log("Block 2 ->", error.name, "|", error.message);
  // TypeError | marks is not a function
}
