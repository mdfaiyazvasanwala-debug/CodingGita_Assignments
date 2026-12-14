// Question:
function validateMarks(marks) {
  if (typeof marks !== "number" || isNaN(marks)) {
    throw new Error("Marks must be a number");
  }
  if (marks < 0) {
    throw new Error("Invalid marks: " + marks + ". Marks cannot be less than 0");
  }
  if (marks > 100) {
    throw new Error("Invalid marks: " + marks + ". Marks cannot be greater than 100");
  }
  return "Valid marks: " + marks;
}

let testValues = [85, -10, 120, "abc"];
for (let i = 0; i < testValues.length; i++) {
  try {
    console.log(validateMarks(testValues[i]));
  } catch (error) {
    console.log("Error:", error.message);
  }
}
