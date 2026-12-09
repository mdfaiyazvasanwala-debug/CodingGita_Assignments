// Question-1
let student1 = {
    name: "Rahul",
    age: 20
};

let key = "name";

console.log(student1.key);  // Wrong
console.log(student1[key]); // Correct

// Question-2
let student2 = {
    name: "Priya",
    "full name": "Priya Sharma"
};

console.log(student2["full name"]);

// Question-3
let student3 = {
    name: "Amit",
    age: 21,
    city: "Surat"
};

// Access properties using keys, not positions
console.log(student3.name);
console.log(student3.age);

// Question-4
let student4 = {
    name: "Neha",

    display: function() {
        return this.name;
    }
};

console.log(student4.display());

// Question-5
let student5 = {
    name: "Karan",
    age: 22,
    "city name": "Ahmedabad"
};

let property = "name";

// Mistake 1: Incorrect property access
// console.log(student5.city name);

// Correct
console.log(student5["city name"]);

// Mistake 2: Incorrect variable key
// console.log(student5.property);

// Correct
console.log(student5[property]);

// Mistake 3: Missing this keyword
student5.display = function() {
    return this.name;
};

console.log(student5.display());