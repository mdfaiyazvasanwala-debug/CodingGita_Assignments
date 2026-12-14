// Question: 
function getData() {
  try {
    console.log("1. Inside try");
    return "Data ready";
  } finally {
    console.log("2. Cleanup done");
  }
}

let result = getData();
console.log("3. Returned value:", result);

// Output order:
//   1. Inside try
//   2. Cleanup done
//   3. Returned value: Data ready
