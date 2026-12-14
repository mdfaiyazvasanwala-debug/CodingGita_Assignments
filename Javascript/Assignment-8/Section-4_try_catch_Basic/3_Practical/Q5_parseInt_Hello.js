// Question:

try {
  let value = parseInt("Hello");
  if (isNaN(value)) {
    throw new Error("Not a number");
  }
  console.log("Number is", value);
} catch (error) {
  console.log("Please enter a valid number");
}

console.log("Program continues after the error");
