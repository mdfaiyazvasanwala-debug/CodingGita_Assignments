// Question-1
let student1 = {
    name: "Rahul",
    subjects: ["Maths", "English", "Science"]
};

console.log(student1.subjects);

// Question-2
let student2 = {
    name: "Priya",
    address: {
        city: "Ahmedabad",
        pincode: 380001
    }
};

console.log(student2.address);

// Question-3
let product = {
    name: "Laptop",
    colors: ["Black", "Silver", "White"],
    manufacturer: {
        name: "ASUS",
        country: "Taiwan"
    }
};

console.log(product.colors);
console.log(product.manufacturer.name);

// Question-4
let student4 = {
    name: "Amit",
    age: 20,

    getDetails: function() {
        return this.name + " is " + this.age + " years old";
    }
};

console.log(student4.getDetails());

// Question-5
let student5 = {
    name: "Karan",
    age: 21,
    subjects: ["Maths", "English"],
    address: { city: "Surat" },

    display: function() {
        return this.name + " - " + this.age;
    }
};

console.log(student5.name);
console.log(student5.age);
console.log(student5.subjects);
console.log(student5.address.city);
console.log(student5.display());