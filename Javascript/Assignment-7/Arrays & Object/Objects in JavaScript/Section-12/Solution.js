// Question-1
let students1 = [
    { name: "Rahul", marks: 80 },
    { name: "Priya", marks: 75 },
    { name: "Amit", marks: 90 }
];

console.log(students1[0].name);

// Question-2
let students2 = [
    { name: "Rohan", marks: 80 },
    { name: "Neha", marks: 75 },
    { name: "Karan", marks: 90 }
];

for (let student of students2) {
    console.log(student.name, student.marks);
}

// Question-3
let products = [
    { name: "Laptop", price: 50000 },
    { name: "Mobile", price: 20000 },
    { name: "Tablet", price: 15000 }
];

for (let product of products) {
    console.log(product.name);
}

// Question-4
let students4 = [
    { name: "Amit", marks: 80 },
    { name: "Priya", marks: 95 },
    { name: "Rahul", marks: 85 }
];

let highest = students4[0];

for (let student of students4) {
    if (student.marks > highest.marks) {
        highest = student;
    }
}

console.log("Highest Marks:", highest.name, highest.marks);

// Question-5
let students5 = [
    { name: "Rahul", marks: 80 },
    { name: "Priya", marks: 75 },
    { name: "Amit", marks: 90 },
    { name: "Neha", marks: 85 },
    { name: "Karan", marks: 70 }
];

let total = 0;

for (let student of students5) {
    total = total + student.marks;
}

let average = total / students5.length;

console.log("Total:", total);
console.log("Average:", average);