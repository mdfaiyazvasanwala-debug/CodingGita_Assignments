// Question-1
var s1 = { name: "Harsh", marks: 88 };
var s2 = {};

s2.name = s1.name;
s2.marks = s1.marks;

s2.marks = 95;

console.log(s1.marks); // 88
console.log(s2.marks); // 95

// Question-2
// Reference copy points to the same object.
// Manual copy creates a separate object.
// Changes in the manual copy do not affect the original.

// Question-3
var original = {
    name: "Riya",
    marks: 92
};

// Reference copy
var referenceCopy = original;

referenceCopy.marks = 80;

console.log("Original:", original);
console.log("Reference Copy:", referenceCopy);

// Manual independent copy
var manualCopy = {};

manualCopy.name = original.name;
manualCopy.marks = original.marks;

manualCopy.marks = 100;

console.log("Original:", original);
console.log("Manual Copy:", manualCopy);

// Question-4
function copyObject(obj) {
    var newObj = {};

    for (var key in obj) {
        newObj[key] = obj[key];
    }

    return newObj;
}

var student = {
    name: "Amit",
    marks: 85
};

var copiedStudent = copyObject(student);

copiedStudent.marks = 95;

console.log("Original:", student);
console.log("Copied:", copiedStudent);