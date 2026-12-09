// Question-1
let student1 = { name: "Amit", age: 20, city: "Surat" };
delete student1.age;
console.log(student1);

// Question-2
let student2 = { name: "Priya", age: 19 };
delete student2.marks;
console.log(student2);

// Question-3
let student3 = {
    name: "Rohan",
    age: 21,
    city: "Rajkot",
    marks: 85
};

delete student3.age;
delete student3.city;
console.log(student3);

// Question-4
let student4 = { name: "Karan", age: 22 };

if ("age" in student4) {
    delete student4.age;
}

console.log(student4);

// Question-5
let student5 = { name: "Neha", age: 20 };

delete student5.age;

console.log(student5);
console.log(student5.age); // undefined