// Question-1
let student1 = {
    display: function() {
        console.log("Welcome to JavaScript!");
    }
};

student1.display();

// Question-2
let student2 = {
    name: "Rahul",

    display: function() {
        console.log(this.name);
    }
};

student2.display();

// Question-3
let student3 = {
    name: "Priya",
    marks: 85,

    getDetails: function() {
        return this.name + " scored " + this.marks;
    }
};

console.log(student3.getDetails());

// Question-4
let student4 = {
    name: "Amit",
    marks: 75,

    checkResult: function() {
        if (this.marks >= 40) {
            return "Pass";
        } else {
            return "Fail";
        }
    }
};

console.log(student4.checkResult());

// Question-5
let student5 = {
    firstName: "Rohan",
    lastName: "Sharma",
    age: 20,

    fullName: function() {
        return this.firstName + " " + this.lastName;
    },

    isAdult: function() {
        return this.age >= 18;
    }
};

console.log(student5.fullName());
console.log(student5.isAdult());