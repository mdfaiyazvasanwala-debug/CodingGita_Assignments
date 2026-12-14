// Question: 
let userName = "Aarav";
try {
  console.log(username);
} catch (error) {
  console.log(error.name + ": " + error.message);
}

// Output (without try/catch):  Uncaught ReferenceError: username is not defined
// JavaScript is CASE-SENSITIVE: userName and username are two different names.
// Fix: console.log(userName);   -> Aarav
console.log(userName);
