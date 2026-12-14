
let studentName = "Chetan";
try {
  console.log(studentNam);        // wrong spelling
} catch (error) {
  console.log("Version 1 ->", error.name + ": " + error.message);
}

// VERSION 2 (corrected):
console.log("Version 2 ->", studentName);
