// Question-1
var x = 50;
var y = x;

y = 100;

console.log(x); // 50
console.log(y); // 100

// Question-2
// Primitive values store actual values.
// Reference types store references to objects in memory.
// Assigning a primitive copies its value.
// Assigning an object copies its reference.

// Question-3
var a = "Hello";
var b = a;

b = "JavaScript";

console.log(a);
console.log(b);

// Question-4
var num1 = 25;
var num2 = num1;

num2 = 50;

console.log("Num1:", num1);
console.log("Num2:", num2);

// Explanation:
// A value copy creates an independent primitive value.
// A reference copy points to the same object in memory.