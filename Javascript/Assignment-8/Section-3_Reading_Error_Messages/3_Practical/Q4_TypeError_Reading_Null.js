// Question:

let student = null;
try {
  console.log(student.name);
} catch (error) {
  console.log(error.name + ": " + error.message);
}
