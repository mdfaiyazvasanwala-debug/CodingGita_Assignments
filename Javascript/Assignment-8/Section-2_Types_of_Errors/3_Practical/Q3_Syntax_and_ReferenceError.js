// Question:

// PROGRAM 1 - Syntax Error
//   console.log("Welcome";
// Message: Uncaught SyntaxError: missing ) after argument list
// (The whole script refuses to run, so it is shown here with eval().)
try {
  eval('console.log("Welcome";');
} catch (error) {
  console.log("Program 1 ->", error.name + ": " + error.message);
}

// PROGRAM 2 - ReferenceError
//   console.log(total);
// Message: Uncaught ReferenceError: total is not defined
try {
  console.log(total);
} catch (error) {
  console.log("Program 2 ->", error.name + ": " + error.message);
}
