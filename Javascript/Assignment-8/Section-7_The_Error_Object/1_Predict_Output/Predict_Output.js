// Question: 
try {
  console.log(x);
} catch (e) {
  console.log(e.name);
  console.log(e.message);
}

// Output:
//   ReferenceError
//   x is not defined
