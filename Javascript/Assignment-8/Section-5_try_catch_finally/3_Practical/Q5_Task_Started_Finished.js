// Question: 
console.log("Task started");

try {
  let result = 100 / unknownValue;       // unknownValue is not declared -> error
  console.log(result);
} catch (error) {
  console.log("Error caught:", error.message);
} finally {
  console.log("Task finished");          // appears whether or not there was an error
}

// Output:
//   Task started
//   Error caught: unknownValue is not defined
//   Task finished
