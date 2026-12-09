// Question-1
var student1 = { name: "Rahul", age: 18 };
var student2 = student1;

student2.name = "Amit";

console.log(student1.name); // Amit
console.log(student2.name); // Amit

// Question-2
// Both variables point to the same object in memory.
// Assigning one object variable to another copies its reference.

// Question-3
var profile = {
    name: "Vikram",
    age: 19,
    course: "CSE"
};

var profile2 = profile;
var profile3 = profile;

profile3.course = "B.Tech";

console.log(profile);

// Question-4
var employee1 = {
    name: "Priya",
    age: 25,
    salary: 30000
};

var employee2 = employee1;
var employee3 = employee1;

employee2.name = "Neha";
employee3.salary = 40000;
employee1.age = 26;

console.log(employee1);