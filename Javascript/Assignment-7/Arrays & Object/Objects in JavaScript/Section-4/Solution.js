let student = {
    name: "Rahul",
    age: 20,
    city: "Ahmedabad",
    course: "B.Tech",
    marks: 85,
    "full address": "Surat, Gujarat"
};

// Question-1
console.log(student.name);
console.log(student.age);

// Question-2
console.log(student["full address"]);

// Question-3
let key = "name";
console.log(student[key]);

// Question-4
console.log(student.name);
console.log(student.age);
console.log(student.city);
console.log(student["course"]);
console.log(student["marks"]);

// Question-5
console.log(student[key]); // Correct
console.log(student.key);  // Incorrect