// Question-1
let student1 = { name: "Arjun", age: 18 };
student1.age = 20;
console.log(student1);

// Question-2
let student2 = { name: "Priya", age: 19, city: "Surat" };
student2.age = 21;
student2["city"] = "Ahmedabad";
console.log(student2);

// Question-3
let student3 = { name: "Rohan", age: 20, marks: 75 };
console.log("Before Update:", student3);

student3.age = 22;
student3.marks = 90;

console.log("After Update:", student3);

// Question-4
let student4 = { age: 19 };
student4.age = "Twenty";
console.log(student4);
console.log(typeof student4.age);

// Question-5
let student5 = { name: "Neha", age: 18 };

let newName = "Kavya";
let newAge = 21;

student5.name = newName;
student5.age = newAge;

console.log(student5);