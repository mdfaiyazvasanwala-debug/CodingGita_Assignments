// ===== Section 8 (Additional) - b. Arrays of Objects =====

console.log("--- C6 ---");
var books = [
  { title: "Atomic Habits", price: 400 },
  { title: "Deep Work", price: 350 }
];
books.push({ title: "Ikigai", price: 300 });
books[0].price = 450;
console.log(books[2].title);  // Ikigai
console.log(books[0].price);  // 450

console.log("--- C7 ---");
var orders = [
  { id: 1, amount: 1500 },
  { id: 2, amount: 2200 },
  { id: 3, amount: 1800 }
];
var result = [];
for (var i = 0; i < orders.length; i++) {
  if (orders[i].amount > 1600) {
    result.push(orders[i]);
  }
}
console.log(result.length); // 2
