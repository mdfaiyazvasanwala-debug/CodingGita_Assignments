// Question: 
function test() {
  try {
    return "From try";
  } finally {
    console.log("Finally runs");
  }
}
console.log(test());

// Output:
//   Finally runs
//   From try