// Question: 
try {
  throw "Invalid input";
} catch (error) {
  console.log("Caught:", error);
}

// Output:
//   Caught: Invalid input
// throw can throw any value; here it is a plain string, so error is that string.
