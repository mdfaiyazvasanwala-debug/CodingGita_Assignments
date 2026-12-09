// Question-1
let student1 = {
    name: "Priya",
    address: {
        city: "Ahmedabad",
        pincode: 380001
    }
};

console.log(student1);

// Question-2
let student2 = {
    name: "Rahul",
    address: {
        city: "Surat",
        pincode: 395003
    }
};

console.log(student2.address.city);

// Question-3
let company = {
    name: "TechNova",
    address: {
        city: "Ahmedabad",
        state: "Gujarat"
    },
    employees: ["Amit", "Neha", "Karan"]
};

console.log(company.address.city);
console.log(company.employees);

// Question-4
let student4 = {
    address: {
        city: "Rajkot",
        pincode: 360001
    }
};

for (let key in student4.address) {
    console.log(key + ": " + student4.address[key]);
}

// Question-5
let student5 = {
    name: "Arjun",
    address: {
        location: {
            city: "Vadodara"
        }
    }
};

console.log(student5.address.location.city);