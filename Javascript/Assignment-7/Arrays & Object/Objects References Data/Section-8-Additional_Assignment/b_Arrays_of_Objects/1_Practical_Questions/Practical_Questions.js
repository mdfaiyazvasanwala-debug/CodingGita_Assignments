// ===== Section 8 (Additional) - b. Arrays of Objects =====

console.log("--- P1 ---");
const bookList = [
  { title: "Atomic Habits", price: 400 },
  { title: "Deep Work", price: 350 },
  { title: "Ikigai", price: 300 },
  { title: "Zero to One", price: 450 }
];
console.log(bookList[2].title); // Ikigai

console.log("--- P2 ---");
var products = [
  { name: "Laptop", price: 50000 },
  { name: "Mobile", price: 20000 },
  { name: "Tablet", price: 15000 }
];
products.push({ name: "Watch", price: 8000 });
products[0].price = 55000;
console.log(products);

console.log("--- P3 ---");
var movies = [
  { title: "Interstellar", rating: 8.6 },
  { title: "Inception", rating: 8.8 },
  { title: "Tenet", rating: 7.5 },
  { title: "Dunkirk", rating: 7.8 },
  { title: "Gravity", rating: 8.7 }
];
const topMovies = movies.filter(m => m.rating >= 8).sort((a, b) => b.rating - a.rating);
console.log(topMovies); // Inception 8.8, Gravity 8.7, Interstellar 8.6

console.log("--- P4 ---");
var cars = [
  { brand: "Hyundai", price: 900000 },
  { brand: "Tata", price: 750000 },
  { brand: "Honda", price: 1100000 },
  { brand: "Maruti", price: 650000 }
];
cars.sort((a, b) => a.price - b.price);
console.log(cars); // Maruti, Tata, Hyundai, Honda

console.log("--- P5 ---");
var courses = [
  { name: "HTML", fees: 3000 },
  { name: "CSS", fees: 2500 },
  { name: "JavaScript", fees: 5000 },
  { name: "React", fees: 7000 }
];
let total = 0;
for (let i = 0; i < courses.length; i++) {
  total += courses[i].fees;
}
console.log("Total:", total);                    // 17500
console.log("Average:", total / courses.length); // 4375
