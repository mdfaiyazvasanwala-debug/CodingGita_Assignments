// Question-1
var s1 = { name: "Rahul", marks: 78 };
var s2 = s1;

s2.marks = 90;
s1.name = "Rahul Patel";

console.log(s1);
console.log(s2);

// Both print the same updated object.

// Question-2
// Both references point to the same object.
// Changing a property through either reference changes that object.
// Only one object exists in memory.

// Question-3
var student = {
    name: "Chirag",
    marks: 85
};

var display = student;

display.name = "Arjun";
student.marks = 95;

console.log(student);

// Question-4
var obj1 = {
    name: "Karan",
    age: 20
};

var obj2 = obj1;

obj2.age = 25;

console.log("Before Reassignment:");
console.log(obj1);
console.log(obj2);

obj2 = {
    name: "Rohan",
    age: 30
};

console.log("After Reassignment:");
console.log(obj1);
console.log(obj2);

// Changing obj2.age affected the original object.
// Reassigning obj2 created a separate new object.