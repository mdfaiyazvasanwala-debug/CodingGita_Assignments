// ===== Section 8 (Additional) - c. Objects Inside Objects and Arrays =====

console.log("--- P1 ---");
const library = {
  name: "City Library",
  books: [
    { title: "Wings of Fire", author: "A. P. J. Abdul Kalam" },
    { title: "Malgudi Days", author: "R. K. Narayan" }
  ]
};
console.log(library.books[1].author); // R. K. Narayan

console.log("--- P2 ---");
var store = {
  name: "Tech World",
  customers: [
    { name: "Ravi", city: "Delhi" },
    { name: "Sneha", city: "Jaipur" },
    { name: "Harsh", city: "Mumbai" }
  ]
};
console.log(store.customers[1].city); // Jaipur

console.log("--- P3 ---");
var shop = {
  shopName: "Gadget Hub",
  items: [
    { name: "Mouse", price: 800 },
    { name: "Keyboard", price: 1500 },
    { name: "Monitor", price: 12000 }
  ]
};
shop.items[1].price = 1800;
console.log(shop.items);

console.log("--- Q6 ---");
var products = [
  { name: "Headphones", price: 2500 },
  { name: "Smartwatch", price: 8000 },
  { name: "Speaker", price: 3500 },
  { name: "Camera", price: 22000 },
  { name: "Powerbank", price: 1500 }
];
const cheap = products.filter(p => p.price < 20000).sort((a, b) => a.price - b.price);
console.log(cheap); // Powerbank, Headphones, Speaker, Smartwatch

console.log("--- Q7 ---");
var movies = [
  { title: "Avatar", rating: 7.8 },
  { title: "Endgame", rating: 8.4 },
  { title: "Joker", rating: 8.4 },
  { title: "Tenet", rating: 7.4 },
  { title: "Dune", rating: 8.0 }
];
movies.sort((a, b) => b.rating - a.rating);
const goodTitles = movies.filter(m => m.rating >= 8).map(m => m.title);
console.log(goodTitles); // [ 'Endgame', 'Joker', 'Dune' ]
