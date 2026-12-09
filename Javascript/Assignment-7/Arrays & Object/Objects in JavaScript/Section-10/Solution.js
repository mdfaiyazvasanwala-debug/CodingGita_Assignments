let student = {
    name: "Rahul",
    age: 20,
    city: "Surat",
    marks: 85
};

// Question-1
for (let key in student) {
    console.log(key);
}

// Question-2
for (let key in student) {
    console.log(student[key]);
}

// Question-3
for (let key in student) {
    console.log(key + ": " + student[key]);
}

// Question-4
let count = 0;

for (let key in student) {
    count++;
}

console.log("Total Properties:", count);

// Question-5
for (let key in student) {
    if (typeof student[key] === "number") {
        console.log(key + ": " + student[key]);
    }
}