// Question: 
try {
  let marks = parseInt("ABC");
  if (isNaN(marks)) {
    throw "Invalid marks";
  }
  console.log("Marks:", marks);
} catch (error) {
  console.log(error);       // Invalid marks
}
