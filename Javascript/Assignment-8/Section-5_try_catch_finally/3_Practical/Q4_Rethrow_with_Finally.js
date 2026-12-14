// Question:
function process() {
  try {
    console.log("1. Try block");
    throw new Error("Something failed");
  } catch (error) {
    console.log("2. Catch block: " + error.message);
    throw error;                         // re-throw
  } finally {
    console.log("3. Finally still executes");
  }
}

try {
  process();
} catch (error) {
  console.log("4. Outer catch got: " + error.message);
}

// Output order:
//   1. Try block
//   2. Catch block: Something failed
//   3. Finally still executes
//   4. Outer catch got: Something failed
