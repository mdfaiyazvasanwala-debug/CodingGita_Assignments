// ===== Section 8 (Additional) - a. Nested Objects =====

console.log("--- P1 ---");
const book = { title: "Wings of Fire", publisher: { name: "Universities Press", year: 1999 } };
console.log(book.publisher.name); // Universities Press

console.log("--- P2 ---");
var order = {
  orderId: 101,
  customer: { name: "Kabir", address: { city: "Pune", pincode: 411001 } }
};
order.customer.address.city = "Hyderabad";
order.customer.address.landmark = "Near Charminar";
console.log(JSON.stringify(order, null, 2));

console.log("--- P3 ---");
var hotel = {
  name: "Sea View",
  location: { city: "Goa", pincode: 403001, state: "Goa" }
};
delete hotel.location.pincode;
console.log(hotel); // { name: 'Sea View', location: { city: 'Goa', state: 'Goa' } }
