// Question:

// LABELS:
//   Error type  -> ReferenceError
//   Description -> discount is not defined
//   Location    -> script.js, line 2

let price = 500;
try {
  console.log(price - discount);
} catch (error) {
  console.log("Error type :", error.name);
  console.log("Description:", error.message);
  console.log("Location   :", error.stack.split("\n")[1].trim());
}
