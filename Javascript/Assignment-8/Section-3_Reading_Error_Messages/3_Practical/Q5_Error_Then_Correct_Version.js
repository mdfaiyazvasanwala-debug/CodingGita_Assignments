// Question: 

try {
  const pi = 3.14;
  pi = 3.14159;
} catch (error) {
  console.log("Version 1 ->", error.name + ": " + error.message);
}

// VERSION 2 (corrected - use let when the value must change):
let pi = 3.14;
pi = 3.14159;
console.log("Version 2 ->", pi);
