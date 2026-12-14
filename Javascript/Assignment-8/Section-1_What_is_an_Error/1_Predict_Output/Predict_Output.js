// Question:-1
// Output:
//   Start
//   ReferenceError: studentName is not defined
// "End" is NEVER printed, because the error stops the program at line 2.
console.log("Start");
try {
  console.log(studentName);
} catch (error) {
  console.log(error.name + ": " + error.message);
}
console.log("End (only printed here because the error was caught)");
