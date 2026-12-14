// Question: 
function calculateBill(price, quantity) {
  if (quantity === undefined) {
    console.warn("Warning: quantity is missing, using 1 as default");
    quantity = 1;
  }
  if (price < 0) {
    console.error("Error: price cannot be negative, bill cannot be calculated");
    return;
  }
  return price * quantity;
}

console.log(calculateBill(200));        // warn, then 200
console.log(calculateBill(-50, 2));     // error, then undefined
console.log(calculateBill(100, 3));     // 300
