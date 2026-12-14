
console.log("Application started");
try {
  console.log(score);
} catch (error) {
  console.log(error.name + ": " + error.message);
}

// FIXED VERSION - declare score before using it:
let score = 80;
console.log(score);
console.log("Application ended");
