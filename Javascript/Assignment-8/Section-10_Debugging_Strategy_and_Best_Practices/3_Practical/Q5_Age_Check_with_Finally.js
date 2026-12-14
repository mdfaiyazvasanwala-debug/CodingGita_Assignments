// Question: 
function checkAge(age) {
  try {
    if (age < 16 || age > 60) {
      throw new Error("Invalid age: " + age + ". Age must be between 16 and 60");
    }
    console.log("Age " + age + " is valid");
  } catch (error) {
    console.error(error.message);
  } finally {
    console.log("Process finished");
  }
}

checkAge(25);    // valid
checkAge(10);    // error (below 16)
checkAge(70);    // error (above 60)
