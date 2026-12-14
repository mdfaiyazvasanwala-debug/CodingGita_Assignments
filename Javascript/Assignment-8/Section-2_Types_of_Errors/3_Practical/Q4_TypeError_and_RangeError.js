// Question: 
try {
  let user = null;
  console.log(user.name);
} catch (error) {
  console.log("Program 1 ->", error.name + ": " + error.message);
}


try {
  let price = 99.5;
  console.log(price.toFixed(150));
} catch (error) {
  console.log("Program 2 ->", error.name + ": " + error.message);
}
