let student = {
    name: "Rahul",
    age: 20,
    city: "Surat",
    marks: 85
};

// Question-1
console.log("age" in student);

// Question-2
console.log(Object.keys(student));

// Question-3
console.log(Object.values(student));
console.log(Object.entries(student));

// Question-4
if ("marks" in student) {
    console.log(student.marks);
} else {
    console.log("Not found");
}

// Question-5
let count = Object.keys(student).length;

console.log("Total Properties:", count);