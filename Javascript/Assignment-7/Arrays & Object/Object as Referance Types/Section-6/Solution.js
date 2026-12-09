// Question-1
var obj1 = { score: 50 };
var obj2 = obj1;

obj2.score = 80;

console.log(obj1.score); // 80

// Mistake: Assuming obj2 is an independent copy.
// Actually, both variables point to the same object.

// Question-2
// Mistake 1: Assuming object assignment creates a new object.
// Actual: It copies the reference.

// Mistake 2: Assuming array assignment creates a new array.
// Actual: Both variables point to the same array.

// Mistake 3: Assuming changing one reference does not affect another.
// Actual: Both references access the same object.

// Mistake 4: Assuming manual copying and reference copying are identical.
// Actual: Manual copying creates a separate object.

// Question-3
var list1 = [1, 2, 3];

// Reference copy (common mistake)
var list2 = list1;

list2.push(4);

console.log("List1:", list1);
console.log("List2:", list2);

// Independent manual copy
var list3 = [];

for (var i = 0; i < list1.length; i++) {
    list3[i] = list1[i];
}

list3[0] = 100;
list3.push(5);

console.log("Original Array:", list1);
console.log("Independent Copy:", list3);

// Question-4
function updateStudent(student) {
    student.marks = 100;
}

var student = {
    name: "Neha",
    marks: 75
};

updateStudent(student);

console.log(student);

// Explanation:
// The function receives a reference to the same object.
// Therefore, changing its property also changes the original object.