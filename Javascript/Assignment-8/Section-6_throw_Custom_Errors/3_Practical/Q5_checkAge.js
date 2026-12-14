// Question: 
function checkAge(age) {
  if (age < 0) {
    throw "Age cannot be negative";
  }
  if (age > 120) {
    throw "Age cannot be more than 120";
  }
  return "Valid age: " + age;
}

try {
  console.log(checkAge(-5));
} catch (error) {
  console.log("Error:", error);     // Error: Age cannot be negative
}

try {
  console.log(checkAge(150));
} catch (error) {
  console.log("Error:", error);     // Error: Age cannot be more than 120
}
